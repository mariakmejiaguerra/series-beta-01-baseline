"""Tarifas de la API (USD por millón de tokens) para estimar cuánto cuesta una corrida.

Estimación: los precios cambian. Esta tabla se contrastó el 2026-12-29 con la página oficial
https://platform.claude.com/docs/en/about-claude/pricing (Sonnet 5.5: 2 y 10; Haiku 5.5: 0,10 y 0,50 para prompts
de hasta 100.000 tokens) y las de Sonnet 5.5 coinciden con lo que bajó el saldo de la Console en tres corridas
reales. La de Haiku 5.5 queda por contrastar con el saldo tras la primera corrida real.

Haiku 5.5 sube de precio para prompts de más de 100.000 tokens; aquí los prompts son de unos miles.
"""

PRICES = {                       # modelo: (entrada, salida)
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}


def cost_usd(model: str, tokens_in: int, tokens_out: int):
    """Costo estimado en USD, o None si no hay tarifa para ese modelo."""
    if model not in PRICES:
        return None
    price_in, price_out = PRICES[model]
    return round((tokens_in * price_in + tokens_out * price_out) / 1_000_000, 4)
