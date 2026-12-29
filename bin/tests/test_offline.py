"""Pruebas sin API: un cliente falso reemplaza a Anthropic. Sin red, sin clave, sin costo.

Uso:   python bin/tests/test_offline.py   (dentro del entorno: conda activate series-beta)

Qué comprueba: que las piezas del harness funcionan juntas. Para ver cómo razona el modelo
real, corre el harness con una API key (ver docs/api-key.md).
"""
import atexit
import contextlib
import io
import os
import shutil
import sys
import time
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "bin"))
sys.path.insert(0, str(ROOT / "bin" / "tests"))
os.environ.setdefault("ANTHROPIC_API_KEY", "clave-falsa")   # no se usa: el cliente es falso

import fake_anthropic as fake   # noqa: E402
import mini_harness as mh       # noqa: E402

mh.Anthropic = fake.FakeAnthropic

RESULTS = ROOT / "results"
BEFORE = set(RESULTS.iterdir()) if RESULTS.exists() else set()
FAILURES = []


def check(cond, msg):
    print(f"  {'ok  ' if cond else 'FAIL'} {msg}")
    if not cond:
        FAILURES.append(msg)


def cleanup():
    """Borra solo las corridas creadas por estas pruebas, aunque alguna falle."""
    if RESULTS.exists():
        for path in set(RESULTS.iterdir()) - BEFORE:
            shutil.rmtree(path, ignore_errors=True)
        if not any(RESULTS.iterdir()) and not BEFORE:
            RESULTS.rmdir()


atexit.register(cleanup)


def campaign(critic_mode="normal", temperature=None):
    fake.MODE["critic"] = critic_mode
    fake.CALLS.clear()
    run = mh.start_run(temperature)
    for seq in mh.load_sequences():
        mh.process_sequence(seq, run)
    return run, mh.finish_run(run)


def by_id(summary, seq_id):
    return next(r for r in summary["results"] if r["id"] == seq_id)


print("1. verdict(): solo cuenta la última palabra")
for text, want in [("... SOBREVIVE", "SOBREVIVE"), ("**SOBREVIVE**", "SOBREVIVE"),
                   ("SOBREVIVE.", "SOBREVIVE"), ("no sobrevive. DESCARTADO", "DESCARTADO"),
                   ("SOBREVIVE pero dudo", "DESCARTADO"), ("", "DESCARTADO")]:
    check(mh.verdict(text) == want, f"verdict({text!r}) == {want}")

print("2. Herramientas del Critic")
check(mh.count_motif("ATTACAATTACAATTACA", "ATTACA") == '{"count": 3, "positions": [0, 6, 12]}',
      "count_motif cuenta y da posiciones")
check('"valid": false' in mh.check_alphabet("ACGN-T"), "check_alphabet detecta caracteres inválidos")

print("3. Campaña completa (modelo falso)")
run, summary = campaign()
check(len(summary["results"]) == 5, "se procesaron las 5 secuencias")
check(all(r["status"] in ("SOBREVIVE", "DESCARTADO") for r in summary["results"]),
      "cada secuencia termina con un veredicto válido")
check(by_id(summary, "seq_002")["status"] == "SOBREVIVE",
      "el patrón real (seq_002) sobrevive: el Critic verificó con la herramienta")
names = sorted(p.name for p in run["dir"].iterdir())
check(names == ["events.jsonl", "meta.json", "notebook.md", "summary.json"],
      "la corrida deja sus 4 archivos")
check((run["dir"] / "notebook.md").read_text().count("## seq_") == 5, "el cuaderno tiene 5 entradas")
check('"tool_call"' in (run["dir"] / "events.jsonl").read_text(), "events.jsonl registra llamadas a herramientas")
check(summary["tokens_in"] > 0 and summary["tokens_out"] > 0, "se cuentan los tokens")
check(summary["model"] and summary["anthropic_version"], "meta.json guarda modelo y versión del SDK")

print("4. Los agentes nunca ven la verdad")
check(not any(("repeat_array" in c["prompt"] or "chance_motif" in c["prompt"]) for c in fake.CALLS),
      "ningún prompt contiene las etiquetas de `truth`")
check("repeat_array" not in (run["dir"] / "notebook.md").read_text(), "el cuaderno tampoco")

print("5. La temperatura llega a la llamada")
campaign(temperature=0.0)
check({c["temperature"] for c in fake.CALLS} == {0.0}, "--temperature 0.0 se envía en cada llamada")

print("6. Dos corridas en el mismo segundo no chocan")
real_datetime = mh.datetime


class FixedClock(real_datetime):
    @classmethod
    def now(cls, tz=None):
        return real_datetime(2026, 1, 1, 12, 0, 0)


mh.datetime = FixedClock
try:
    first, second = mh.start_run(None), mh.start_run(None)
finally:
    mh.datetime = real_datetime
check(first["dir"] != second["dir"] and first["dir"].is_dir() and second["dir"].is_dir(),
      "cada corrida tiene su propia carpeta aunque el reloj marque lo mismo")

print("7. Limitaciones conocidas (se corrigen en el post 02; estas pruebas fijan el comportamiento actual)")
_, s = campaign("truncate")
r = by_id(s, "seq_002")
check(r["status"] == "DESCARTADO" and r["critic_stopped"] == "end_turn",
      "LIMITACIÓN: un Critic cortado por max_tokens descarta un patrón real y no deja rastro")
_, s = campaign("loop")
r = by_id(s, "seq_002")
check(r["status"] == "DESCARTADO" and r["critic_stopped"] == "max_steps",
      "LIMITACIÓN: un Critic que agota max_steps cuenta como descarte")

print("8. TUI")
try:
    from rich.console import Console
    import tui_harness
except ImportError:
    print("  skip rich no está instalado (conda activate series-beta)")
else:
    state = {"seq_001": "SOBREVIVE", "seq_002": "criticizing", "seq_003": "queued"}
    ui = {"events": deque(["C → modelo (paso 1)"]), "messages": deque(["[critic · seq_001] ok"]),
          "step": 1, "agent": "critic", "tokens": 1234}
    console = Console(width=100, record=True, force_terminal=False, file=io.StringIO())
    console.print(tui_harness.render(state, ui, time.time(), {"commit": "abc1234"}))
    text = console.export_text()
    check(all(t in text for t in ("seq_001", "SOBREVIVE", "criticizing", "queued", "1,234 tok", "abc1234")),
          "render() pinta secuencias, estados, tokens y commit")
    fake.MODE["critic"] = "normal"
    sys.argv = ["tui_harness.py"]
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        tui_harness.main()
    check("sobrevivieron" in out.getvalue(), "tui_harness.main() corre de principio a fin")

print()
if FAILURES:
    print(f"{len(FAILURES)} prueba(s) fallaron")
    sys.exit(1)
print("Todo bien: las piezas del harness funcionan juntas (sin API).")
