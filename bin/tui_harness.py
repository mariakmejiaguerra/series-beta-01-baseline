"""
Vista de terminal para mini_harness. SIN lógica propia: solo pinta eventos.
Uso:  python bin/tui_harness.py [--shuffle SEED] [--n N] [--budget-tokens T] [--temperature X]
"""
import argparse
import time
from collections import deque

from rich.console import Group
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

from mini_harness import (MODEL, MAX_STEPS, add_args, start_from_args, run_campaign,
                          print_summary)

GLYPH = {"queued": ("○", "grey62"), "exploring": ("●", "cyan"), "criticizing": ("●", "yellow"),
         "SOBREVIVE": ("✔", "bold green"), "DESCARTADO": ("✘", "red"),
         "INCOMPLETO": ("⚠", "bold magenta"), "unread": ("░", "grey50")}
COLS = 10

def short(t, n=200):
    t = " ".join(str(t).split())
    return t if len(t) <= n else t[:n - 1] + "…"

def plate(state):
    """Una celda por secuencia: se ve de un vistazo qué se leyó y qué no, con 5 o con 100."""
    t = Text()
    for i, st in enumerate(state.values()):
        glyph, style = GLYPH[st]
        t.append(glyph + " ", style=style)
        if (i + 1) % COLS == 0:
            t.append("\n")
    return t

def render(state, ui, started, meta):
    vals = list(state.values())
    done = sum(s in ("SOBREVIVE", "DESCARTADO", "INCOMPLETO") for s in vals)
    surv, inc, unread = vals.count("SOBREVIVE"), vals.count("INCOMPLETO"), vals.count("unread")
    loop = f"{ui['agent'] or '-'} · paso {ui['step']}/{MAX_STEPS}"
    bar = (f" {meta['commit']} · {MODEL} · {done}/{len(vals)} · {surv}✔ · {inc}⚠ · {unread}░ · "
           f"{ui['tokens']:,} tok · {int(time.time() - started)}s")
    legend = Text("○ cola  ● leyendo  ✔ sobrevive  ✘ descartado  ⚠ incompleto  ░ sin leer", style="grey70")
    return Group(
        Panel(Group(plate(state), legend), title=f"placa · {len(vals)} secuencias", border_style="grey50"),
        Panel(Text("\n".join(ui["events"]) or "…"), title=f"loop · {loop}", border_style="grey50"),
        Panel(Text("\n\n".join(ui["messages"]) or "esperando…"), title="mensajes", border_style="grey50"),
        Text(bar, style="grey70"),
    )

def main():
    ap = argparse.ArgumentParser()
    add_args(ap)
    a = ap.parse_args()

    run, seqs = start_from_args(a)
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
        summary = run_campaign(run, seqs, a.budget_tokens, on_event=on_event)
        time.sleep(2)
    print_summary(summary)

if __name__ == "__main__":
    main()
