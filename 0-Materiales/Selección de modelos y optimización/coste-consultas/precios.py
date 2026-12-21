"""Precios en dólares por millón de tokens, consultados el 21 de diciembre de 2026.

Pueden cambiar: https://platform.claude.com/docs/en/about-claude/pricing
"""
PRECIOS = {
    "claude-sonnet-5-6": {"entrada": 2.00, "escritura_cache": 2.50, "lectura_cache": 0.10, "salida": 10.00},
    "claude-haiku-5-5": {"entrada": 0.10, "escritura_cache": 0.125, "lectura_cache": 0.01, "salida": 0.50},
}
