"""Pruebas sin API: un cliente falso hace de modelo. Sin red, sin clave, sin costo.

Uso:   pytest        (dentro del entorno: conda activate series-beta)
       o el panel de pruebas de VSCode ("Configure Python Tests" > pytest).

Qué comprueban: que las piezas del harness funcionan juntas. Para ver cómo razona el modelo
real, corre el harness (ver docs/api-key.md).
"""
import contextlib
import io
import sys
import time
from collections import deque

import pytest

import fake_anthropic as fake
import mini_harness as mh
from conftest import by_id


# 1. verdict(): solo cuenta la última palabra
@pytest.mark.parametrize("text, want", [
    ("... SOBREVIVE", "SOBREVIVE"), ("**SOBREVIVE**", "SOBREVIVE"),
    ("SOBREVIVE.", "SOBREVIVE"), ("no sobrevive. DESCARTADO", "DESCARTADO"),
    ("SOBREVIVE pero dudo", "DESCARTADO"), ("", "DESCARTADO"),
])
def test_verdict_only_counts_the_last_word(text, want):
    assert mh.verdict(text) == want


# 2. Herramientas del Critic
def test_count_motif_counts_and_gives_positions():
    assert mh.count_motif("ATTACAATTACAATTACA", "ATTACA") == '{"count": 3, "positions": [0, 6, 12]}'


def test_check_alphabet_flags_invalid_characters():
    assert '"valid": false' in mh.check_alphabet("ACGN-T")


# 3. Campaña completa (modelo falso)
def test_campaign_processes_five_sequences_with_valid_verdicts(campaign):
    _, summary = campaign()
    assert len(summary["results"]) == 5
    assert all(r["status"] in ("SOBREVIVE", "DESCARTADO") for r in summary["results"])


def test_real_pattern_survives_because_the_critic_verified_it(campaign):
    _, summary = campaign()
    assert by_id(summary, "seq_002")["status"] == "SOBREVIVE"


def test_run_leaves_its_four_files(campaign):
    run, _ = campaign()
    assert sorted(p.name for p in run["dir"].iterdir()) == [
        "events.jsonl", "meta.json", "notebook.md", "summary.json"]


def test_notebook_has_one_entry_per_sequence(campaign):
    run, _ = campaign()
    assert (run["dir"] / "notebook.md").read_text().count("## seq_") == 5


def test_events_log_tool_calls(campaign):
    run, _ = campaign()
    assert '"tool_call"' in (run["dir"] / "events.jsonl").read_text()


def test_tokens_are_counted(campaign):
    _, summary = campaign()
    assert summary["tokens_in"] > 0 and summary["tokens_out"] > 0


def test_meta_records_model_and_sdk_version(campaign):
    _, summary = campaign()
    assert summary["model"] and summary["anthropic_version"]


# 4. Los agentes nunca ven la verdad
def test_no_prompt_contains_the_truth_labels(campaign):
    campaign()
    assert not any(("repeat_array" in c["prompt"] or "chance_motif" in c["prompt"]) for c in fake.CALLS)


def test_notebook_does_not_contain_the_truth_labels(campaign):
    run, _ = campaign()
    assert "repeat_array" not in (run["dir"] / "notebook.md").read_text()


# 4b. Cada respuesta deja su stop_reason y los tipos de bloque en events.jsonl
def _token_events(run):
    import json
    lines = (run["dir"] / "events.jsonl").read_text().splitlines()
    return [e for e in map(json.loads, lines) if e["type"] == "tokens"]


def test_events_record_stop_reason_and_block_types(campaign):
    run, _ = campaign()
    events = _token_events(run)
    assert events and all("stop_reason" in e and "blocks" in e for e in events)
    assert {"tool_use", "end_turn"} <= {e["stop_reason"] for e in events}
    assert ["tool_use"] in [e["blocks"] for e in events]


def test_a_truncated_critic_leaves_max_tokens_in_the_events(campaign):
    run, _ = campaign("truncate")
    assert "max_tokens" in {e["stop_reason"] for e in _token_events(run) if e["agent"] == "critic"}


# 5. La temperatura llega a la llamada
def test_no_sampling_parameter_is_ever_sent(campaign):
    """Haiku 5.5 puede responder 400 a temperature/top_p/top_k: el harness no los envía."""
    campaign()
    assert fake.CALLS and {c["temperature"] for c in fake.CALLS} == {None}


# 6. Dos corridas en el mismo segundo no chocan
def test_runs_in_the_same_second_do_not_collide(monkeypatch):
    real_datetime = mh.datetime

    class FixedClock(real_datetime):
        @classmethod
        def now(cls, tz=None):
            return real_datetime(2026, 1, 1, 12, 0, 0)

    monkeypatch.setattr(mh, "datetime", FixedClock)
    first, second = mh.start_run(), mh.start_run()
    assert first["dir"] != second["dir"] and first["dir"].is_dir() and second["dir"].is_dir()


# 7. Un corte o un bucle no es un veredicto: la secuencia queda INCOMPLETO
def test_truncated_critic_leaves_the_sequence_incomplete(campaign):
    _, summary = campaign("truncate")
    r = by_id(summary, "seq_002")
    assert r["status"] == "INCOMPLETO" and r["critic_stopped"] == "max_tokens"


def test_critic_that_exhausts_max_steps_leaves_the_sequence_incomplete(campaign):
    _, summary = campaign("loop")
    r = by_id(summary, "seq_002")
    assert r["status"] == "INCOMPLETO" and r["critic_stopped"] == "max_steps"


def test_truncated_explorer_leaves_the_sequence_incomplete(campaign):
    _, summary = campaign(explorer_mode="truncate")
    assert all(r["status"] == "INCOMPLETO" and r["explorer_stopped"] == "max_tokens"
               for r in summary["results"])


def test_incomplete_sequences_never_count_as_survivors(campaign):
    _, summary = campaign("truncate")
    assert summary["survivors"] == [] and "seq_002" in summary["incomplete"]


def test_notebook_says_why_a_sequence_is_incomplete(campaign):
    run, _ = campaign("truncate")
    assert "INCOMPLETO (explorer: end_turn, critic: max_tokens)" in (run["dir"] / "notebook.md").read_text()


def test_a_normal_campaign_has_no_incomplete_sequences(campaign):
    _, summary = campaign()
    assert summary["incomplete"] == []


# 8. TUI
def test_render_paints_the_plate_the_counts_tokens_and_commit():
    pytest.importorskip("rich")
    from rich.console import Console
    import tui_harness
    state = {"seq_001": "SOBREVIVE", "seq_002": "criticizing", "seq_003": "queued",
             "seq_004": "INCOMPLETO", "seq_005": "unread"}
    ui = {"events": deque(["C → modelo (paso 1)"]), "messages": deque(["[critic · seq_001] ok"]),
          "step": 1, "agent": "critic", "tokens": 1234}
    console = Console(width=100, record=True, force_terminal=False, file=io.StringIO())
    console.print(tui_harness.render(state, ui, time.time(), {"commit": "abc1234"}))
    text = console.export_text()
    assert all(t in text for t in ("placa · 5 secuencias", "✔", "●", "○", "⚠", "░", "1⚠", "1░", "1,234 tok", "abc1234"))


def test_tui_main_runs_from_start_to_finish(monkeypatch):
    pytest.importorskip("rich")
    import tui_harness
    monkeypatch.setattr(sys, "argv", ["tui_harness.py"])
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        tui_harness.main()
    assert "Leídas 5/5" in out.getvalue()


# 9. Qué datos se usan
def test_harness_data_selects_the_sequences_and_meta_records_it(campaign, monkeypatch):
    monkeypatch.setenv("HARNESS_DATA", "data/dataset_v1.json")
    assert len(mh.load_sequences()) == 40
    run = mh.start_run()
    assert run["meta"]["data"] == "data/dataset_v1.json" and run["meta"]["n_sequences"] == 40


def test_the_default_data_is_the_toy(campaign):
    run, summary = campaign()
    assert summary["data"] == "data/toy_sequences.json" and summary["n_sequences"] == 5


# 10. Selección de secuencias, presupuesto de tokens y cobertura
def _ids(seqs):
    return [s["id"] for s in seqs]


def test_select_keeps_the_order_without_shuffle():
    seqs = mh.load_sequences()
    assert _ids(mh.select_sequences(seqs)) == _ids(seqs)


def test_shuffle_is_reproducible_and_depends_on_the_seed():
    seqs = mh.load_sequences()
    assert _ids(mh.select_sequences(seqs, shuffle=1)) == _ids(mh.select_sequences(seqs, shuffle=1))
    assert _ids(mh.select_sequences(seqs, shuffle=1)) != _ids(mh.select_sequences(seqs, shuffle=2))


def test_n_takes_a_sample_of_that_size():
    assert len(mh.select_sequences(mh.load_sequences(), shuffle=3, n=2)) == 2


def test_meta_records_the_selection_options_and_the_dataset_hash():
    run = mh.start_run(shuffle=7, n=3, budget_tokens=900)
    meta = run["meta"]
    assert (meta["shuffle_seed"], meta["n"], meta["budget_tokens"]) == (7, 3, 900)
    assert len(meta["dataset_sha"]) == 8


def test_without_a_budget_everything_is_read(campaign):
    _, summary = campaign()
    c = summary["coverage"]
    assert c["read"] == c["selected"] == 5 and c["unread"] == [] and c["tokens_over_budget"] == 0


def test_the_budget_stops_the_run_and_leaves_the_rest_unread():
    events = []
    run = mh.start_run(budget_tokens=1)
    summary = mh.run_campaign(run, mh.load_sequences(), budget_tokens=1, on_event=events.append)
    c = summary["coverage"]
    assert c["read"] == 1 and c["unread"] == ["seq_002", "seq_003", "seq_004", "seq_005"]
    assert [e["seq"] for e in events if e.get("stage") == "unread"] == c["unread"]
    assert c["tokens_over_budget"] == c["tokens_used"] - 1 > 0      # la última secuencia se pasa del tope


def test_a_planted_pattern_left_unread_counts_as_missed_unread():
    run = mh.start_run(budget_tokens=1)
    c = mh.run_campaign(run, mh.load_sequences(), budget_tokens=1)["coverage"]
    assert c["missed_unread"] == ["seq_002"] and c["found"] == []


def test_coverage_tells_found_from_missed(campaign):
    c = campaign()[1]["coverage"]
    assert c["found"] == ["seq_002"] and c["missed_unread"] == c["missed_read"] == c["missed_incomplete"] == []


def test_a_planted_pattern_in_a_cut_sequence_counts_as_missed_incomplete(campaign):
    c = campaign("truncate")[1]["coverage"]
    assert c["missed_incomplete"] == ["seq_002"] and c["found"] == []


def test_false_positives_are_survivors_without_the_planted_array(campaign):
    c = campaign()[1]["coverage"]
    assert "seq_002" not in c["false_positives"]


def test_every_call_uses_the_same_max_tokens_and_meta_records_it(campaign):
    run, _ = campaign()
    assert {c["max_tokens"] for c in fake.CALLS} == {8000}
    assert run["meta"]["max_tokens"] == 8000
