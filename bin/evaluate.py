"""Compara contra `truth`: las reglas de la línea base y, si se da, una corrida del harness.

Uso:  python bin/evaluate.py                                   # reglas sobre el toy
      python bin/evaluate.py --data data/dataset_v2.json       # reglas sobre otro conjunto
      python bin/evaluate.py results/<corrida>/summary.json    # reglas y harness, sobre los datos de esa corrida
      python bin/evaluate.py results/*/summary.json            # varias repeticiones de la misma configuración

Positivo real = truth "repeat_array". Una secuencia INCOMPLETO del harness no se cuenta como acierto
ni como error: se informa aparte.
"""
import argparse
import json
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
    if summary:                                  # las reglas se miden sobre las mismas secuencias que el harness
        done = {r["id"] for r in summary["results"]}
        sequences = [s for s in sequences if s["id"] in done]
    truths = {s["id"]: s["truth"] for s in sequences}
    rows = {name: confusion(rule_predictions(sequences, rule), truths) for name, rule in RULES.items()}
    if summary:
        rows["harness"] = confusion(harness_predictions(summary), truths)
    return rows


def repetitions(summaries: list, sequences: list) -> list:
    """Una fila por repetición: aciertos, incompletas y costo. Mide cuánto varía la misma configuración."""
    truths = {s["id"]: s["truth"] for s in sequences}
    rows = []
    for sm in summaries:
        c = confusion(harness_predictions(sm), truths)
        rows.append({"run": sm["run_id"], "aciertos": c["tp"] + c["tn"], "decididas": c["tp"] + c["fp"] + c["tn"] + c["fn"],
                     "incompletas": c["sin_veredicto"], "tp": c["tp"], "fp": c["fp"], "fn": c["fn"],
                     "costo": sm.get("cost_usd_estimate")})
    return rows


def print_repetitions(rows: list):
    print(f"\n{len(rows)} repeticiones independientes (misma configuración)")
    print(f"{'corrida':<22} aciertos  incompletas  tp fp fn  USD")
    for r in rows:
        usd = f"{r['costo']:.4f}" if r["costo"] is not None else "-"
        print(f"{r['run']:<22} {r['aciertos']:>3}/{r['decididas']:<4} {r['incompletas']:>8}  {r['tp']:>4}{r['fp']:>3}{r['fn']:>3}  {usd}")
    hits = [r["aciertos"] for r in rows]
    print(f"aciertos: mínimo {min(hits)} · máximo {max(hits)} · media {sum(hits) / len(hits):.1f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("summaries", nargs="*", type=Path, help="summary.json de una o más corridas")
    ap.add_argument("--data", help="conjunto de secuencias (por defecto: el de la corrida, o el toy)")
    a = ap.parse_args()
    all_summaries = [json.loads(p.read_text()) for p in a.summaries]
    summary = all_summaries[0] if all_summaries else None
    data = a.data or (summary or {}).get("data") or "data/toy_sequences.json"
    path = Path(data) if Path(data).is_absolute() else ROOT / data
    sequences = json.loads(path.read_text())
    n = len(summary["results"]) if summary else len(sequences)
    print(f"datos: {data} · {n} de {len(sequences)} secuencias evaluadas")
    print(f"{'método':<10} {'aciertos':<28} tp fp tn fn")
    rows = report(sequences, summary)
    for name, c in rows.items():
        print(f"{name:<10} {c['aciertos']:<28} {c['tp']:>2} {c['fp']:>2} {c['tn']:>2} {c['fn']:>2}")
    cov = (summary or {}).get("coverage")
    if cov:
        print(f"\ncobertura: {cov['read']}/{cov['selected']} leídas · {len(cov['unread'])} sin leer "
              f"({len(cov['missed_unread'])} con el patrón real) · {len(cov['missed_incomplete'])} patrones en secuencias incompletas")
    if len(all_summaries) > 1:
        print_repetitions(repetitions(all_summaries, sequences))
        return
    cost = (summary or {}).get("cost_usd_estimate")
    if summary and cost is not None:
        right = rows["harness"]["tp"] + rows["harness"]["tn"]
        per = f"{cost / right:.4f} USD por acierto" if right else "sin aciertos"
        print(f"\nharness ({summary['model']}): {cost:.4f} USD estimados · {per}. Las reglas cuestan 0.")


if __name__ == "__main__":
    main()
