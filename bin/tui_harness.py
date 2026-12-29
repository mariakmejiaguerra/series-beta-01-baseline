"""
Vista de terminal para mini_harness. SIN lógica propia: solo pinta eventos.
Uso:  python bin/tui_harness.py [--temperature 0.0]
"""
import argparse
import time
from collections import deque

from rich.console import Group
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from mini_harness import (MODEL, MAX_STEPS, load_sequences, start_run,
                          process_sequence, finish_run)

STYLES = {"queued": "grey62", "exploring": "cyan", "criticizing": "yellow",
          "SOBREVIVE": "bold green", "DESCARTADO": "bold red", "INCOMPLETO": "bold magenta"}

def short(t, n=200):
    t = " ".join(str(t).split())
    return t if len(t) <= n else t[:n - 1] + "…"

def render(state, ui, started, meta):
    table = Table(box=None, expand=True, padding=(0, 1))
    table.add_column("secuencia"); table.add_column("estado")
    for sid, st in state.items():
        table.add_row(sid, Text(st, style=STYLES[st]))
    done = sum(s in ("SOBREVIVE", "DESCARTADO", "INCOMPLETO") for s in state.values())
    surv = sum(s == "SOBREVIVE" for s in state.values())
    inc = sum(s == "INCOMPLETO" for s in state.values())
    loop = f"{ui['agent'] or '-'} · paso {ui['step']}/{MAX_STEPS}"
    bar = (f" {meta['commit']} · {MODEL} · {done}/{len(state)} · {surv} sobreviven · "
           f"{str(inc) + ' incompletas · ' if inc else ''}{ui['tokens']:,} tok · {int(time.time() - started)}s")
    return Group(
        Panel(table, title="mini harness", border_style="grey50"),
        Panel(Text("\n".join(ui["events"]) or "…"), title=f"loop · {loop}", border_style="grey50"),
        Panel(Text("\n\n".join(ui["messages"]) or "esperando…"), title="mensajes", border_style="grey50"),
        Text(bar, style="grey70"),
    )

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--temperature", type=float, default=None)
    args = ap.parse_args()

    seqs = load_sequences()
    run = start_run(args.temperature)
    state = {s["id"]: "queued" for s in seqs}
    ui = {"events": deque(maxlen=8), "messages": deque(maxlen=3),
          "step": 0, "agent": "", "tokens": 0}
    started = time.time()

    def on_event(e):
        t = e["type"]
        if t == "stage":
            state[e["seq"]] = e["stage"]; return
        ui["agent"] = e.get("agent", ui["agent"])
        tag = e.get("agent", "?")[0].upper()
        if t == "model_call":
            ui["step"] = e["step"]; ui["events"].append(f"{tag} → modelo (paso {e['step']})")
        elif t == "tokens":
            ui["tokens"] += e["in"] + e["out"]
        elif t == "tool_call":
            ui["events"].append(f"{tag} → {e['name']}({short(e['args'], 30)})")
        elif t == "tool_result":
            ui["events"].append(f"{tag} ← {short(e['result'], 40)}")
        elif t == "done":
            cut = e.get("stop_reason") not in (None, "end_turn")
            ui["events"].append(f"{tag} ⚠ cortado ({e['stop_reason']})" if cut else f"{tag} ✓ terminó")
            ui["messages"].append(f"[{e['agent']} · {e['seq']}] {short(e['text'])}")

    with Live(get_renderable=lambda: render(state, ui, started, run["meta"]),
              refresh_per_second=4):
        for seq in seqs:
            process_sequence(seq, run, on_event=on_event)
        time.sleep(2)
    s = finish_run(run)
    print(f"results/{run['id']}/ · sobrevivieron: {s['survivors'] or 'ninguna'}"
          f" · incompletas: {s['incomplete'] or 'ninguna'}")

if __name__ == "__main__":
    main()
