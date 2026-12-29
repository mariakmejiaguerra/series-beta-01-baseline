import pricing
import evaluate


def test_cost_matches_the_receipt_of_a_real_run():
    # corrida 2 del post 00: 32.249 tokens de entrada, 17.462 de salida; el saldo bajó 0,24 USD
    assert abs(pricing.cost_usd("claude-sonnet-5-5", 32249, 17462) - 0.24) < 0.005


def test_haiku_costs_less_than_sonnet():
    assert pricing.cost_usd("claude-haiku-5-5", 30000, 18000) < pricing.cost_usd("claude-sonnet-5-5", 30000, 18000) / 10


def test_unknown_model_has_no_price():
    assert pricing.cost_usd("un-modelo-sin-tarifa", 1000, 1000) is None


def test_summary_carries_the_estimated_cost(campaign):
    _, summary = campaign()
    assert summary["cost_usd_estimate"] is not None and summary["cost_usd_estimate"] > 0


def test_evaluate_prints_cost_per_correct_answer(campaign, tmp_path, monkeypatch, capsys):
    import json
    _, summary = campaign()
    path = tmp_path / "summary.json"
    path.write_text(json.dumps(summary))
    monkeypatch.setattr("sys.argv", ["evaluate.py", str(path)])
    evaluate.main()
    assert "USD por acierto" in capsys.readouterr().out
