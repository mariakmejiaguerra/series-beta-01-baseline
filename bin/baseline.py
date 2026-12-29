"""Línea base sin IA: tres reglas fijas que miran la secuencia y dicen si hay un patrón.

Positivo = "hay un patrón" (el equivalente a SOBREVIVE). Las reglas no ven `truth`.

- copias:    algún k-mer (6 <= k <= 11) aparece al menos MIN_COPIES veces.
- repetida:  alguna subsecuencia de al menos MIN_REPEAT pb aparece dos veces sin solaparse.
- siempre_no: nunca ve un patrón. Es la referencia mínima: con pocos positivos, acierta casi siempre.

Los umbrales son parte de la regla, no se ajustan después de ver resultados. Se fijaron con el toy de
5 secuencias, donde el array tiene 5 copias: MIN_COPIES = 5, y MIN_REPEAT = 8 deja fuera los 5-meros
que el azar produce con facilidad en 50 pb. Los arrays de `make_dataset.py` tienen de 4 a 6 copias, así
que `copias` no detecta los de 4: es una consecuencia de no reajustar el umbral.
"""
from collections import Counter

MIN_COPIES = 5
MIN_REPEAT = 8


def max_copies(dna: str, kmin: int = 6, kmax: int = 11) -> int:
    """Mayor número de copias de un mismo k-mer, con k entre kmin y kmax."""
    best = 0
    for k in range(kmin, kmax + 1):
        counts = Counter(dna[i:i + k] for i in range(len(dna) - k + 1))
        if counts:
            best = max(best, counts.most_common(1)[0][1])
    return best


def longest_repeat(dna: str) -> int:
    """Largo de la subsecuencia más larga que aparece dos veces sin solaparse."""
    for k in range(len(dna) // 2, 0, -1):
        first = {}
        for i in range(len(dna) - k + 1):
            kmer = dna[i:i + k]
            if kmer in first and i - first[kmer] >= k:
                return k
            first.setdefault(kmer, i)
    return 0


def predict_copies(dna: str) -> bool:
    return max_copies(dna) >= MIN_COPIES


def predict_repeat(dna: str) -> bool:
    return longest_repeat(dna) >= MIN_REPEAT


def predict_never(dna: str) -> bool:
    return False


RULES = {"copias": predict_copies, "repetida": predict_repeat, "siempre_no": predict_never}
