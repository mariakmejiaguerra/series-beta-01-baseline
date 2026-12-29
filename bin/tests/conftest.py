"""Configuración de pytest: un cliente falso reemplaza a Anthropic (sin red, sin clave, sin costo)."""
import shutil
from pathlib import Path

import pytest

import fake_anthropic as fake
import mini_harness as mh

RESULTS = Path(__file__).resolve().parent.parent.parent / "results"


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    """Cada prueba usa el cliente falso y deja `results/` como lo encontró."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "clave-falsa")      # no se usa: el cliente es falso
    monkeypatch.setattr(mh, "Anthropic", fake.FakeAnthropic)
    fake.MODE.update(critic="normal", explorer="normal")
    before = set(RESULTS.iterdir()) if RESULTS.exists() else set()
    yield
    if RESULTS.exists():
        for path in set(RESULTS.iterdir()) - before:
            shutil.rmtree(path, ignore_errors=True)
        if not before and not any(RESULTS.iterdir()):
            RESULTS.rmdir()


@pytest.fixture
def campaign():
    """campaign(critic_mode, temperature, explorer_mode) corre las 5 secuencias y devuelve (run, summary)."""
    def _campaign(critic_mode="normal", temperature=None, explorer_mode="normal"):
        fake.MODE.update(critic=critic_mode, explorer=explorer_mode)
        fake.CALLS.clear()
        run = mh.start_run(temperature)
        for seq in mh.load_sequences():
            mh.process_sequence(seq, run)
        return run, mh.finish_run(run)
    return _campaign


def by_id(summary, seq_id):
    return next(r for r in summary["results"] if r["id"] == seq_id)
