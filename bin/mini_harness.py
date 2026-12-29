"""
MINI HARNESS: Gestiona tareas descompuestas, Explorer + Critic, cuaderno
compartido y falsificación antes de reportar. Todo con un while (agent_loop.py).

Vocabulario (el mismo del preprint de Anthropic; glosario completo en el README):
  tarea      analizar una secuencia: un Explorer y un Critic (process_sequence)
  corrida    una ejecución del harness; deja una carpeta results/<corrida>/ (start_run)
  campaña    todas las tareas de una corrida sobre un conjunto de datos (run_campaign)
  réplica    la misma campaña lanzada otra vez, para medir cuánto varía (evaluate.py con varias corridas)

Uso:  python bin/mini_harness.py [--shuffle SEED] [--n N] [--budget-tokens T]
Credenciales: `ant auth login` o ANTHROPIC_API_KEY en el entorno (docs/api-key.md).
"""
import argparse
import hashlib
import json
import os
import random
import subprocess
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

from anthropic import Anthropic
from agent_loop import agent_loop, MAX_TOKENS
from null_model import shuffle_null, MODES, MAX_N
from pricing import cost_usd

ROOT = Path(__file__).resolve().parent.parent
MODEL = os.environ.get("HARNESS_MODEL", "claude-sonnet-5-5")
MAX_STEPS = 8

# ---------- datos y prompts viven fuera del código ----------
DEFAULT_DATA = "data/toy_sequences.json"

def data_file():
    """Qué conjunto de secuencias se usa: HARNESS_DATA (ruta relativa al repo o absoluta) o el toy."""
    path = Path(os.environ.get("HARNESS_DATA", DEFAULT_DATA))
    return path if path.is_absolute() else ROOT / path

def load_sequences():
    return json.loads(data_file().read_text())

def dataset_sha():
    return hashlib.sha1(data_file().read_bytes()).hexdigest()[:8]

def select_sequences(seqs, shuffle=None, n=None):
    """Con shuffle el orden es aleatorio pero reproducible (semilla).
    Con n además es una muestra al azar, como muestrear una base de datos."""
    seqs = list(seqs)
    if shuffle is not None:
        random.Random(shuffle).shuffle(seqs)
    return seqs[:n] if n else seqs

def load_prompt(name):
    return (ROOT / "assets" / f"{name}.txt").read_text()

# ---------- herramientas del Critic: falsificar es calcular ----------
def count_motif(dna: str, motif: str) -> str:
    pos = [i for i in range(len(dna) - len(motif) + 1) if dna.startswith(motif, i)]
    return json.dumps({"count": len(pos), "positions": pos})

def check_alphabet(dna: str) -> str:
    bad = sorted(set(dna) - set("ACGT"))
    return json.dumps({"valid": not bad, "invalid_chars": bad})

CRITIC_TOOLS = [
    {"name": "count_motif",
     "description": "Cuenta apariciones (y posiciones) de un motivo en una secuencia de ADN.",
     "input_schema": {"type": "object",
                      "properties": {"dna": {"type": "string"}, "motif": {"type": "string"}},
                      "required": ["dna", "motif"]}},
    {"name": "check_alphabet",
     "description": "Verifica que la secuencia solo contenga A, C, G, T.",
     "input_schema": {"type": "object",
                      "properties": {"dna": {"type": "string"}},
                      "required": ["dna"]}},
    {"name": "shuffle_null",
     "description": ("Control por azar: cuenta el motivo en n secuencias nulas del mismo largo y da cuántas "
                     "igualan o superan lo observado (p_value). mode 'composicion' baraja la secuencia; "
                     "'markov1' simula un modelo de Markov de orden 1 ajustado a ella."),
     "input_schema": {"type": "object",
                      "properties": {"dna": {"type": "string"}, "motif": {"type": "string"},
                                     "mode": {"type": "string", "enum": list(MODES)},
                                     "n": {"type": "integer", "description": f"máximo {MAX_N}"}},
                      "required": ["dna", "motif"]}},
]
CRITIC_IMPLS = {"count_motif": count_motif, "check_alphabet": check_alphabet, "shuffle_null": shuffle_null}

# ---------- una corrida = una carpeta ----------
def commit_hash():
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                       text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "nogit"

def start_run(shuffle=None, n=None, budget_tokens=None):
    commit = commit_hash()
    base = f"{datetime.now():%Y%m%d-%H%M%S}_{commit}"
    run_id, attempt = base, 1
    while True:                                   # mkdir falla si la carpeta existe: nunca pisa otra corrida
        d = ROOT / "results" / run_id
        try:
            d.mkdir(parents=True)
            break
        except FileExistsError:
            attempt += 1
            run_id = f"{base}-{attempt}"
    meta = {"run_id": run_id, "commit": commit, "model": MODEL,
            "anthropic_version": version("anthropic"), "sampling": "default",
            "max_steps": MAX_STEPS, "max_tokens": MAX_TOKENS, "data": os.environ.get("HARNESS_DATA", DEFAULT_DATA),
            "dataset_sha": dataset_sha(), "n_sequences": len(load_sequences()),
            "shuffle_seed": shuffle, "n": n, "budget_tokens": budget_tokens,
            "date": datetime.now().isoformat(timespec="seconds")}
    (d / "meta.json").write_text(json.dumps(meta, indent=2))
    return {"id": run_id, "dir": d, "meta": meta,
            "client": Anthropic(), "results": [], "queue": [], "truth": {}}

def read_notebook(run):
    p = run["dir"] / "notebook.md"
    return p.read_text() if p.exists() else "(cuaderno vacío, eres el primer agente)"

def write_notebook(run, entry):
    with open(run["dir"] / "notebook.md", "a") as f:
        f.write(entry + "\n\n")

def verdict(review: str) -> str:
    """Solo la última palabra cuenta: 'no sobrevive' en el cuerpo no engaña."""
    words = review.strip().split()
    last = words[-1].strip("*.:;,").upper() if words else ""
    return "SOBREVIVE" if last == "SOBREVIVE" else "DESCARTADO"

# ---------- orquestación ÚNICA: la usan el CLI y el TUI ----------
def process_sequence(seq, run, on_event=None):
    notify = on_event or (lambda e: None)
    log = open(run["dir"] / "events.jsonl", "a")

    def emit(agent):
        def _e(ev):
            ev = {**ev, "agent": agent, "seq": seq["id"]}
            log.write(json.dumps(ev) + "\n"); log.flush()
            notify(ev)
        return _e

    client = run["client"]

    notify({"type": "stage", "stage": "exploring", "seq": seq["id"]})
    ex = agent_loop(client, MODEL, "Eres un asistente de análisis de secuencias.",
                    load_prompt("explorer").format(notebook=read_notebook(run),
                                                   sequence_id=seq["id"], dna=seq["dna"]),
                    max_steps=MAX_STEPS, on_event=emit("explorer"))

    notify({"type": "stage", "stage": "criticizing", "seq": seq["id"]})
    cr = agent_loop(client, MODEL, "Eres un revisor escéptico que usa herramientas.",
                    load_prompt("critic").format(sequence_id=seq["id"], dna=seq["dna"],
                                                 finding=ex["text"]),
                    tools=CRITIC_TOOLS, impls=CRITIC_IMPLS,
                    max_steps=MAX_STEPS, on_event=emit("critic"))

    # Un corte (max_tokens) o un bucle (max_steps) no es un veredicto: la secuencia queda INCOMPLETO
    complete = ex["stopped"] == "end_turn" and cr["stopped"] == "end_turn"
    status = verdict(cr["text"]) if complete else "INCOMPLETO"
    why = "" if complete else f" (explorer: {ex['stopped']}, critic: {cr['stopped']})"
    write_notebook(run, f"## {seq['id']}\n**Explorer:** {ex['text']}\n\n"
                        f"**Critic:** {cr['text']}\n\n**Estado final:** {status}{why}")
    log.close()
    res = {"id": seq["id"], "status": status, "truth": seq.get("truth"),
           "tokens_in": ex["tokens_in"] + cr["tokens_in"],
           "tokens_out": ex["tokens_out"] + cr["tokens_out"],
           "explorer_stopped": ex["stopped"], "critic_stopped": cr["stopped"]}
    run["results"].append(res)
    notify({"type": "stage", "stage": status, "seq": seq["id"]})
    return res

# Una campaña es el conjunto de tareas de una corrida; una réplica es otra campaña con la misma configuración.
def tokens_used(run):
    return sum(r["tokens_in"] + r["tokens_out"] for r in run["results"])

def run_campaign(run, seqs, budget_tokens=None, on_event=None):
    """Procesa en orden hasta agotar el presupuesto de tokens. Lo que no alcanza queda SIN LEER.
    El presupuesto se revisa antes de empezar cada secuencia: la última puede pasarse de él."""
    notify = on_event or (lambda e: None)
    run["queue"] = [s["id"] for s in seqs]
    run["truth"] = {s["id"]: s.get("truth") for s in seqs}
    run["meta"]["order"] = run["queue"]
    (run["dir"] / "meta.json").write_text(json.dumps(run["meta"], indent=2))
    for i, seq in enumerate(seqs):
        if budget_tokens and tokens_used(run) >= budget_tokens:
            for rest in seqs[i:]:
                notify({"type": "stage", "stage": "unread", "seq": rest["id"]})
            break
        process_sequence(seq, run, on_event=on_event)
    return finish_run(run, budget_tokens)

def finish_run(run, budget_tokens=None):
    r = run["results"]
    truth = run.get("truth", {})
    queue = run.get("queue") or [x["id"] for x in r]
    read = [x["id"] for x in r]
    unread = [s for s in queue if s not in read]
    status = {x["id"]: x["status"] for x in r}
    planted = [s for s in queue if truth.get(s) == "repeat_array"]
    surv = [x["id"] for x in r if x["status"] == "SOBREVIVE"]
    used = tokens_used(run)
    coverage = {
        "selected": len(queue), "read": len(read), "unread": unread,
        "unread_pct": round(100 * len(unread) / max(1, len(queue)), 1),
        "planted_in_sample": planted,
        "found": [s for s in planted if status.get(s) == "SOBREVIVE"],
        "missed_unread": [s for s in planted if s in unread],
        "missed_read": [s for s in planted if status.get(s) == "DESCARTADO"],
        "missed_incomplete": [s for s in planted if status.get(s) == "INCOMPLETO"],
        "false_positives": [s for s in surv if truth.get(s) != "repeat_array"],
        "budget_tokens": budget_tokens, "tokens_used": used,
        "tokens_over_budget": max(0, used - budget_tokens) if budget_tokens else 0,
    }
    summary = {**run["meta"], "coverage": coverage, "results": r,
               "survivors": surv,
               "incomplete": [x["id"] for x in r if x["status"] == "INCOMPLETO"],
               "tokens_in": sum(x["tokens_in"] for x in r),
               "tokens_out": sum(x["tokens_out"] for x in r)}
    summary["cost_usd_estimate"] = cost_usd(summary["model"], summary["tokens_in"], summary["tokens_out"])
    (run["dir"] / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary

def add_args(ap):
    ap.add_argument("--shuffle", type=int, default=None, metavar="SEED", help="orden aleatorio reproducible")
    ap.add_argument("--n", type=int, default=None, help="muestra de N secuencias")
    ap.add_argument("--budget-tokens", type=int, default=None,
                    help="deja de leer al pasar este total; lo demás queda sin leer")

def start_from_args(a):
    run = start_run(a.shuffle, a.n, a.budget_tokens)
    return run, select_sequences(load_sequences(), a.shuffle, a.n)

def print_summary(s):
    c = s["coverage"]
    cost = f" · ~{s['cost_usd_estimate']:.2f} USD" if s.get("cost_usd_estimate") is not None else ""
    print(f"\nLeídas {c['read']}/{c['selected']} · sin leer {len(c['unread'])} ({c['unread_pct']}%) · "
          f"incompletas {len(s['incomplete'])} · {s['tokens_in'] + s['tokens_out']:,} tokens{cost}")
    print(f"Patrones reales en la muestra: {len(c['planted_in_sample'])} · encontrados {len(c['found'])} · "
          f"perdidos sin leer {len(c['missed_unread'])} · leídos pero descartados {len(c['missed_read'])} · "
          f"incompletos {len(c['missed_incomplete'])} · falsos positivos {len(c['false_positives'])}")
    print(f"results/{s['run_id']}/")

def main():
    ap = argparse.ArgumentParser()
    add_args(ap)
    a = ap.parse_args()
    run, seqs = start_from_args(a)

    def show(e):
        if e["type"] == "stage" and e["stage"] in ("SOBREVIVE", "DESCARTADO", "INCOMPLETO"):
            print(f"{e['seq']}: {e['stage']} (verdad: {run['truth'].get(e['seq'])})")

    print_summary(run_campaign(run, seqs, a.budget_tokens, on_event=show))

if __name__ == "__main__":
    main()
