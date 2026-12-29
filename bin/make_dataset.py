"""Genera un conjunto de secuencias de forma reproducible (semilla fija).

Tres tipos, con `truth`:
- repeat_array : 4 a 6 copias de un motivo de 6 a 8 pb, separadas por 2 a 4 pb (el positivo).
- chance_motif : un 6-mer que aparece dos veces por azar.
- none         : el resto. Su significado depende de --none:
    sin-repeticiones  ningún 6-mer aparece dos veces (versión 1: "sin repeticiones").
    sin-array         secuencia aleatoria sin el array plantado; la mitad lleva una repetición
                      exacta incidental de 8 a 14 pb (versión 2: "sin el array plantado").

Con la misma semilla, los dos modos producen los mismos repeat_array y chance_motif en las mismas
posiciones: solo cambian las secuencias `none`.

Uso:  python bin/make_dataset.py --none sin-repeticiones --out data/dataset_v1.json
      python bin/make_dataset.py --none sin-array         --out data/dataset_v2.json
"""
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NT = "ACGT"
LENGTH = 50


def rnd(rng, k):
    return "".join(rng.choice(NT) for _ in range(k))


def has_repeated_kmer(dna, k=6):
    seen = set()
    for i in range(len(dna) - k + 1):
        kmer = dna[i:i + k]
        if kmer in seen:
            return True
        seen.add(kmer)
    return False


def make_repeat(rng):
    motif = rnd(rng, rng.randint(6, 8))
    array = "".join(motif + rnd(rng, rng.randint(2, 4)) for _ in range(rng.randint(4, 6)))
    return rnd(rng, 4) + array + rnd(rng, 4)


def make_chance(rng):
    motif = rnd(rng, 6)
    return rnd(rng, 10) + motif + rnd(rng, 14) + motif + rnd(rng, 14)


def make_none_without_repeats(rng):
    while True:
        dna = rnd(rng, LENGTH)
        if not has_repeated_kmer(dna):
            return dna


def make_none_without_array(rng):
    dna = rnd(rng, LENGTH)
    if rng.random() < 0.5:                               # repetición exacta incidental, dos copias
        k = rng.randint(8, 14)
        src = rng.randint(0, LENGTH - 2 * k)
        dst = rng.randint(src + k, LENGTH - k)
        dna = dna[:dst] + dna[src:src + k] + dna[dst + k:]
    return dna


NONE_MAKERS = {"sin-repeticiones": make_none_without_repeats, "sin-array": make_none_without_array}


def build(n=40, n_repeat=10, n_chance=6, none="sin-repeticiones", seed=7):
    rng = random.Random(seed)                            # positivos, azar y orden
    rng_none = random.Random(seed + 1)                   # solo las `none`: no altera lo anterior
    rows = [(make_repeat(rng), "repeat_array") for _ in range(n_repeat)]
    rows += [(make_chance(rng), "chance_motif") for _ in range(n_chance)]
    rows += [(NONE_MAKERS[none](rng_none), "none") for _ in range(n - n_repeat - n_chance)]
    rng.shuffle(rows)                                    # el archivo no queda agrupado por tipo
    return [{"id": f"seq_{i:03d}", "dna": dna, "truth": truth} for i, (dna, truth) in enumerate(rows, 1)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--repeat", type=int, default=10, help="cuántas repeat_array")
    ap.add_argument("--chance", type=int, default=6, help="cuántas chance_motif")
    ap.add_argument("--none", choices=sorted(NONE_MAKERS), default="sin-repeticiones")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    data = build(a.n, a.repeat, a.chance, a.none, a.seed)
    out = a.out if a.out.is_absolute() else ROOT / a.out
    out.write_text(json.dumps(data, indent=1) + "\n")
    print(f"{len(data)} secuencias -> {out} ({a.repeat} repeat_array, {a.chance} chance_motif, "
          f"{len(data) - a.repeat - a.chance} none: {a.none})")


if __name__ == "__main__":
    main()
