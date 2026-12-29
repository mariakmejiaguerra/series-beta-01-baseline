"""Tarifas de la API (USD por millón de tokens) para estimar cuánto cuesta una corrida.

Estimación: los precios cambian y esta tabla se escribió el 2026-12-29 a partir de páginas de terceros
que citan la lista de precios de Anthropic; las de Sonnet 5.5 coinciden con lo que bajó el saldo de la
Console en tres corridas reales. Antes de publicar cifras, verifícalas en
https://platform.claude.com/docs/en/about-claude/pricing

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
