"""Demo del TUI sin API: un cliente falso hace de modelo, con una pausa por llamada para que se vea el movimiento.

Uso:   python bin/tests/demo_tui.py [--delay 0.3] [--data data/dataset_v2.json]

Sirve para ensayar el encuadre de una grabación (tamaño de ventana, fuente) sin gastar API, y para
ver el TUI en movimiento sin clave. --delay 2 imita la latencia de una corrida real.
Los veredictos son reglas fijas del cliente falso. La carpeta de la corrida se elimina al terminar.
"""
import argparse
import atexit
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "bin"))
sys.path.insert(0, str(ROOT / "bin" / "tests"))
os.environ.setdefault("ANTHROPIC_API_KEY", "clave-falsa")   # no se usa: el cliente es falso

import fake_anthropic as fake   # noqa: E402
import mini_harness as mh       # noqa: E402
import tui_harness              # noqa: E402

ap = argparse.ArgumentParser(description="TUI con cliente falso (sin API)")
ap.add_argument("--delay", type=float, default=0.3, help="segundos de pausa por llamada al modelo falso")
ap.add_argument("--data", default=None, help="conjunto de secuencias, p. ej. data/dataset_v2.json")
args = ap.parse_args()
if args.data:
    os.environ["HARNESS_DATA"] = args.data

RESULTS = ROOT / "results"
BEFORE = set(RESULTS.iterdir()) if RESULTS.exists() else set()


def cleanup():
    """Elimina la carpeta de esta demo para que no se confunda con una corrida real."""
    if RESULTS.exists():
        for path in set(RESULTS.iterdir()) - BEFORE:
            shutil.rmtree(path, ignore_errors=True)
        if not any(RESULTS.iterdir()) and not BEFORE:
            RESULTS.rmdir()
    print("Demo con cliente falso (sin API). Carpeta de la corrida eliminada.")


atexit.register(cleanup)
fake.DELAY = args.delay
mh.Anthropic = fake.FakeAnthropic
sys.argv = ["tui_harness.py"]
tui_harness.main()
