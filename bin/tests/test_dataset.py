"""El generador de datos: reproducible, y las dos definiciones de `none`."""
from collections import Counter

import pytest

import make_dataset as md


@pytest.fixture(scope="module")
def v1():
    return md.build(none="sin-repeticiones")


@pytest.fixture(scope="module")
def v2():
    return md.build(none="sin-array")


def test_composition(v1):
    assert len(v1) == 40
    assert Counter(s["truth"] for s in v1) == {"none": 24, "repeat_array": 10, "chance_motif": 6}
    assert [s["id"] for s in v1][:2] == ["seq_001", "seq_002"]


def test_same_seed_gives_the_same_data(v1):
    assert md.build(none="sin-repeticiones") == v1


def test_a_different_seed_gives_different_data(v1):
    assert md.build(none="sin-repeticiones", seed=8) != v1


def test_v1_none_has_no_repeated_6mer(v1):
    nones = [s["dna"] for s in v1 if s["truth"] == "none"]
    assert nones and not any(md.has_repeated_kmer(d) for d in nones)


def test_v2_none_keeps_the_array_out_but_allows_incidental_repeats(v2):
    import baseline
    nones = [s["dna"] for s in v2 if s["truth"] == "none"]
    assert any(baseline.longest_repeat(d) >= 8 for d in nones)       # hay repeticiones incidentales
    assert not any(baseline.max_copies(d) >= 5 for d in nones)       # pero ninguna es un array


def test_only_the_none_sequences_differ_between_versions(v1, v2):
    for a, b in zip(v1, v2):
        assert a["id"] == b["id"] and a["truth"] == b["truth"]
        if a["truth"] != "none":
            assert a["dna"] == b["dna"]
    assert [a["dna"] for a in v1 if a["truth"] == "none"] != [b["dna"] for b in v2 if b["truth"] == "none"]


def test_every_sequence_is_acgt_and_has_a_plausible_length(v1, v2):
    for s in v1 + v2:
        assert set(s["dna"]) <= set("ACGT") and 45 <= len(s["dna"]) <= 80


def test_repeat_arrays_have_four_to_six_copies(v1):
    import baseline
    for s in v1:
        if s["truth"] == "repeat_array":
            assert baseline.max_copies(s["dna"], kmin=6, kmax=8) >= 4
