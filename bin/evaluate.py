"""Compara contra `truth`: las reglas de la línea base y, si se da, una corrida del harness.

Uso:  python bin/evaluate.py                                   # solo las reglas
      python bin/evaluate.py results/<corrida>/summary.json    # reglas y harness

Positivo real = truth "repeat_array". Una secuencia INCOMPLETO del harness no se cuenta como acierto
ni como error: se informa aparte.
"""
import json
import sys
from pathlib import Path

from baseline import RULES

ROOT = Path(__file__).resolve().parent.parent
POSITIVE = "repeat_array"


def confusion(predictions: dict, truths: dict) -> dict:
    """predictions: id -> True/False/None (None = sin veredicto). truths: id -> etiqueta."""
    c = {"tp": 0, "fp": 0, "tn": 0, "fn": 0, "sin_veredicto": 0}
    for sid, pred in predictions.items():
        real = truths[sid] == POSITIVE
        if pred is None:
            c["sin_veredicto"] += 1
        elif pred and real:
            c["tp"] += 1
        elif pred and not real:
            c["fp"] += 1
        elif not pred and real:
            c["fn"] += 1
        else:
            c["tn"] += 1
    decided = c["tp"] + c["fp"] + c["tn"] + c["fn"]
    c["aciertos"] = f"{c['tp'] + c['tn']}/{decided}" + (f" (+{c['sin_veredicto']} sin veredicto)" if c["sin_veredicto"] else "")
    return c


def rule_predictions(sequences: list, rule) -> dict:
    return {s["id"]: rule(s["dna"]) for s in sequences}


def harness_predictions(summary: dict) -> dict:
    out = {}
    for r in summary["results"]:
        out[r["id"]] = None if r["status"] == "INCOMPLETO" else r["status"] == "SOBREVIVE"
    return out


def report(sequences: list, summary: dict | None = None) -> dict:
    truths = {s["id"]: s["truth"] for s in sequences}
    rows = {name: confusion(rule_predictions(sequences, rule), truths) for name, rule in RULES.items()}
    if summary:
        rows["harness"] = confusion(harness_predictions(summary), truths)
    return rows


def main():
    sequences = json.loads((ROOT / "data" / "toy_sequences.json").read_text())
    summary = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else None
    print(f"{'método':<10} {'aciertos':<28} tp fp tn fn")
    for name, c in report(sequences, summary).items():
        print(f"{name:<10} {c['aciertos']:<28} {c['tp']:>2} {c['fp']:>2} {c['tn']:>2} {c['fn']:>2}")


if __name__ == "__main__":
    main()
