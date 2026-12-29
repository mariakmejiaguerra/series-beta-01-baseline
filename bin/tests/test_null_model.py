"""shuffle_null: el control por azar que el Critic usa para falsificar."""
import json
import random

import mini_harness as mh
import null_model as nm

ARRAY = "CAGTAAGTCCAGTAAGTCCAGTAAGTCCAGTAAGTCCAGTAAGTCC"      # 5 copias de GTAAGT, p mínimo con 1000 nulos = 1/1001
PLAIN = "ACGTCATGGACTTCAGGCATCCGATTGCAAGCTTGACCGTAAT"           # sin repeticiones


def run(*a, **k):
    return json.loads(nm.shuffle_null(*a, **k))


def test_same_call_gives_same_result():
    assert nm.shuffle_null(ARRAY, "GTAAGT") == nm.shuffle_null(ARRAY, "GTAAGT")


def test_a_tandem_array_is_far_from_chance():
    r = run(ARRAY, "GTAAGT")
    assert r["observed"] == 5 and r["p_value"] <= 0.005


def test_a_motif_that_appears_by_chance_has_a_large_p():
    r = run(PLAIN, "ATC")
    assert r["observed"] >= 1 and r["p_value"] > 0.2


def test_the_count_matches_count_motif():
    assert run(ARRAY, "GTAAGT")["observed"] == json.loads(mh.count_motif(ARRAY, "GTAAGT"))["count"]


def test_shuffling_conserves_the_composition():
    assert sorted(nm._shuffled(ARRAY, random.Random(3))) == sorted(ARRAY)


def test_markov1_keeps_the_length_and_warns_about_circularity():
    assert len(nm._markov1(ARRAY, random.Random(3))) == len(ARRAY)
    r = run(ARRAY, "GTAAGT", mode="markov1")
    assert r["mode"] == "markov1" and "warning" in r and 0 < r["p_value"] <= 1


def test_n_is_capped():
    assert run(PLAIN, "GCA", n=10**9)["n"] == nm.MAX_N


def test_bad_input_returns_an_error_instead_of_raising():
    assert "error" in run(PLAIN, "XYZ")
    assert "error" in run(PLAIN, "GCA", mode="otro")
    assert "error" in run("ACG", "ACGTACGT")


def test_the_critic_has_the_tool_and_its_prompt_names_it():
    assert "shuffle_null" in {t["name"] for t in mh.CRITIC_TOOLS}
    assert "shuffle_null" in mh.CRITIC_IMPLS
    assert "shuffle_null" in mh.load_prompt("critic")


def test_markov1_absorbs_part_of_the_pattern_because_it_fits_the_same_sequence():
    """La circularidad que el Critic señaló a mano: ajustar el nulo a la secuencia lo vuelve más permisivo."""
    assert run(ARRAY, "GTAAGT", mode="markov1")["p_value"] > run(ARRAY, "GTAAGT")["p_value"]
