"""La línea base sin IA y la evaluación contra `truth`."""
import pytest

import baseline
import evaluate
import mini_harness as mh


def test_max_copies_counts_the_most_repeated_kmer():
    assert baseline.max_copies("GATTACA" * 5) >= 5
    assert baseline.max_copies("ACGTTGCATGCCAGT") == 1


def test_longest_repeat_ignores_overlapping_copies():
    assert baseline.longest_repeat("AAAAAAAA") == 4           # dos copias de AAAA, sin solape
    assert baseline.longest_repeat("ACGTACGTTT") >= 4


def test_rules_never_see_truth():
    import inspect
    assert "truth" not in inspect.getsource(baseline).replace("`truth`", "")


@pytest.fixture
def toy():
    return mh.load_sequences()


def test_copies_rule_separates_the_planted_array_in_the_toy_data(toy):
    got = {s["id"]: baseline.predict_copies(s["dna"]) for s in toy}
    assert got == {"seq_001": False, "seq_002": True, "seq_003": False,
                   "seq_004": False, "seq_005": False}


def test_repeat_rule_flags_the_repeats_labelled_none(toy):
    got = {s["id"]: baseline.predict_repeat(s["dna"]) for s in toy}
    assert got["seq_001"] and got["seq_003"]                  # `none` con repeticiones exactas
    assert not got["seq_005"]


def test_confusion_counts_and_keeps_incomplete_apart():
    truths = {"a": "repeat_array", "b": "none", "c": "none", "d": "repeat_array"}
    c = evaluate.confusion({"a": True, "b": True, "c": False, "d": None}, truths)
    assert (c["tp"], c["fp"], c["tn"], c["fn"], c["sin_veredicto"]) == (1, 1, 1, 0, 1)
    assert c["aciertos"].startswith("2/3")


def test_report_includes_the_harness_when_given_a_summary(toy):
    summary = {"results": [{"id": s["id"], "status": "SOBREVIVE" if s["id"] == "seq_002" else "DESCARTADO"}
                           for s in toy]}
    rows = evaluate.report(toy, summary)
    assert set(rows) == {"copias", "repetida", "siempre_no", "harness"}
    assert rows["harness"]["tp"] == 1 and rows["harness"]["fp"] == 0


def test_always_no_sets_the_floor(toy):
    row = evaluate.report(toy)["siempre_no"]
    assert (row["tp"], row["fp"], row["tn"], row["fn"]) == (0, 0, 4, 1)


def test_evaluate_script_prints_a_table(capsys, monkeypatch):
    monkeypatch.setattr("sys.argv", ["evaluate.py"])
    evaluate.main()
    out = capsys.readouterr().out
    assert "copias" in out and "repetida" in out


def test_evaluate_reads_the_data_named_in_the_summary(tmp_path, monkeypatch, capsys):
    summary = {"data": "data/dataset_v2.json",
               "results": [{"id": "seq_001", "status": "DESCARTADO"}]}
    path = tmp_path / "summary.json"
    path.write_text(__import__("json").dumps(summary))
    monkeypatch.setattr("sys.argv", ["evaluate.py", str(path)])
    evaluate.main()
    out = capsys.readouterr().out
    assert "data/dataset_v2.json · 1 de 40 secuencias evaluadas" in out


def test_rules_are_measured_on_the_same_sequences_as_a_partial_run():
    seqs = mh.load_sequences()
    partial = {"results": [{"id": "seq_002", "status": "SOBREVIVE"}]}
    rows = evaluate.report(seqs, partial)
    assert rows["copias"]["tp"] == 1 and sum(rows["copias"][k] for k in ("tp", "fp", "tn", "fn")) == 1
    assert rows["harness"]["tp"] == 1


def test_evaluate_reports_the_coverage_of_a_run(tmp_path, monkeypatch, capsys, campaign):
    import json
    run = mh.start_run(budget_tokens=1)
    summary = mh.run_campaign(run, mh.load_sequences(), budget_tokens=1)
    path = tmp_path / "summary.json"
    path.write_text(json.dumps(summary))
    monkeypatch.setattr("sys.argv", ["evaluate.py", str(path)])
    evaluate.main()
    assert "cobertura: 1/5 leídas · 4 sin leer (1 con el patrón real)" in capsys.readouterr().out


def test_evaluate_reports_the_spread_between_repetitions(tmp_path, monkeypatch, capsys, campaign):
    import json
    paths = []
    for i in range(2):
        _, summary = campaign("normal" if i == 0 else "truncate")
        p = tmp_path / f"s{i}.json"
        p.write_text(json.dumps(summary))
        paths.append(str(p))
    monkeypatch.setattr("sys.argv", ["evaluate.py", *paths])
    evaluate.main()
    out = capsys.readouterr().out
    assert "2 repeticiones independientes" in out
    assert "mínimo" in out and "máximo" in out
