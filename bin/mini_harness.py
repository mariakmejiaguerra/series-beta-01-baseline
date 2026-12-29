"""
MINI HARNESS: Gestiona tareas descompuestas, Explorer + Critic, cuaderno
compartido y falsificación antes de reportar. Todo con un while (agent_loop.py).

Uso:  python bin/mini_harness.py [--temperature 0.0]
Credenciales: `ant auth login` o ANTHROPIC_API_KEY en el entorno (docs/api-key.md).
"""
import argparse
import json
import os
import subprocess
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

from anthropic import Anthropic
from agent_loop import agent_loop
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
]
CRITIC_IMPLS = {"count_motif": count_motif, "check_alphabet": check_alphabet}

# ---------- una corrida = una carpeta ----------
def commit_hash():
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                       text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return "nogit"

def start_run(temperature=None):
    commit = commit_hash()
    base = f"{datetime.now():%Y%m%d-%H%M%S}_{commit}"
    run_id, n = base, 1
    while True:                                   # mkdir falla si la carpeta existe: nunca pisa otra corrida
        d = ROOT / "results" / run_id
        try:
            d.mkdir(parents=True)
            break
        except FileExistsError:
            n += 1
            run_id = f"{base}-{n}"
    meta = {"run_id": run_id, "commit": commit, "model": MODEL,
            "anthropic_version": version("anthropic"), "temperature": temperature,
            "max_steps": MAX_STEPS, "data": os.environ.get("HARNESS_DATA", DEFAULT_DATA),
            "n_sequences": len(load_sequences()),
            "date": datetime.now().isoformat(timespec="seconds")}
    (d / "meta.json").write_text(json.dumps(meta, indent=2))
    return {"id": run_id, "dir": d, "meta": meta, "temperature": temperature,
            "client": Anthropic(), "results": []}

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

    client, T = run["client"], run["temperature"]

    notify({"type": "stage", "stage": "exploring", "seq": seq["id"]})
    ex = agent_loop(client, MODEL, "Eres un asistente de análisis de secuencias.",
                    load_prompt("explorer").format(notebook=read_notebook(run),
                                                   sequence_id=seq["id"], dna=seq["dna"]),
                    max_steps=MAX_STEPS, temperature=T, on_event=emit("explorer"))

    notify({"type": "stage", "stage": "criticizing", "seq": seq["id"]})
    cr = agent_loop(client, MODEL, "Eres un revisor escéptico que usa herramientas.",
                    load_prompt("critic").format(sequence_id=seq["id"], dna=seq["dna"],
                                                 finding=ex["text"]),
                    tools=CRITIC_TOOLS, impls=CRITIC_IMPLS,
                    max_steps=MAX_STEPS, temperature=T, on_event=emit("critic"))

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

def finish_run(run):
    r = run["results"]
    summary = {**run["meta"], "results": r,
               "survivors": [x["id"] for x in r if x["status"] == "SOBREVIVE"],
               "incomplete": [x["id"] for x in r if x["status"] == "INCOMPLETO"],
               "tokens_in": sum(x["tokens_in"] for x in r),
               "tokens_out": sum(x["tokens_out"] for x in r)}
    summary["cost_usd_estimate"] = cost_usd(summary["model"], summary["tokens_in"], summary["tokens_out"])
    (run["dir"] / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--temperature", type=float, default=None)
    args = ap.parse_args()
    run = start_run(args.temperature)

    def show(e):
        if e["type"] == "tool_call":
            print(f"  [{e['agent']}] → {e['name']}")

    for seq in load_sequences():
        res = process_sequence(seq, run, on_event=show)
        print(f"{res['id']}: {res['status']} (verdad: {res['truth']})")
    s = finish_run(run)
    print(f"\nSobrevivieron: {s['survivors'] or 'ninguna'} · incompletas: {s['incomplete'] or 'ninguna'} · "
          f"{s['tokens_in'] + s['tokens_out']:,} tokens · results/{run['id']}/")

if __name__ == "__main__":
    main()
