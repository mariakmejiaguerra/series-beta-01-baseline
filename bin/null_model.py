"""Herramienta de falsificación del Critic: ¿cuántas veces aparecería el motivo por azar?

shuffle_null compara el recuento observado con el de n secuencias nulas del mismo largo:
  composicion  baraja la secuencia: conserva cuántas A, C, G, T hay, pero no su orden.
  markov1      simula con un modelo de Markov de orden 1 ajustado a la propia secuencia: conserva
               también cuánto sigue cada base a cuál (dinucleótidos), en promedio.
La semilla es fija: la misma llamada da siempre el mismo resultado. El recuento cuenta apariciones que
se solapan, igual que count_motif.
"""
import json
import random

SEED = 1
MAX_N = 5000
MODES = ("composicion", "markov1")


def count_overlapping(dna: str, motif: str) -> int:
    return sum(dna.startswith(motif, i) for i in range(len(dna) - len(motif) + 1))


def _shuffled(dna: str, rng: random.Random) -> str:
    bases = list(dna)
    rng.shuffle(bases)
    return "".join(bases)


def _markov1(dna: str, rng: random.Random) -> str:
    follows = {}
    for a, b in zip(dna, dna[1:]):
        follows.setdefault(a, []).append(b)
    out = [dna[0]]
    while len(out) < len(dna):
        options = follows.get(out[-1]) or list(dna)      # una base sin sucesor (la última) cae a la composición
        out.append(rng.choice(options))
    return "".join(out)


def shuffle_null(dna: str, motif: str, mode: str = "composicion", n: int = 1000) -> str:
    n = max(1, min(int(n), MAX_N))
    if mode not in MODES:
        return json.dumps({"error": f"mode debe ser uno de {list(MODES)}"})
    if not motif or set(motif) - set("ACGT") or set(dna) - set("ACGT"):
        return json.dumps({"error": "dna y motif deben ser no vacíos y solo A, C, G, T"})
    if len(motif) > len(dna):
        return json.dumps({"error": "el motivo es más largo que la secuencia"})
    rng = random.Random(SEED)
    make = _shuffled if mode == "composicion" else _markov1
    observed = count_overlapping(dna, motif)
    null = [count_overlapping(make(dna, rng), motif) for _ in range(n)]
    out = {"mode": mode, "n": n, "seed": SEED, "observed": observed,
           "null_mean": round(sum(null) / n, 3), "null_max": max(null),
           "null_at_least_observed": sum(c >= observed for c in null),
           "p_value": round((1 + sum(c >= observed for c in null)) / (1 + n), 4)}
    if mode == "markov1":
        out["warning"] = "los parámetros se estiman de la misma secuencia donde se busca el motivo"
    return json.dumps(out)
