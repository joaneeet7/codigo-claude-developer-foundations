"""Consultas sobre el contrato de un cliente de Brújula, una consultora.

Uso: python consultas.py
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import json
from datetime import datetime
from pathlib import Path

import anthropic

MODELO = "claude-sonnet-5-6"
CARPETA = Path(__file__).parent
INSTRUCCIONES = (CARPETA / "documentos/instrucciones.md").read_text(encoding="utf-8")
CONTRATO = (CARPETA / "documentos/contrato_arrendamiento.md").read_text(encoding="utf-8")
PREGUNTAS = json.loads((CARPETA / "preguntas.json").read_text(encoding="utf-8"))


def construir_peticion(pregunta, modelo=MODELO):
    """Devuelve los parámetros de la petición a la Messages API."""
    return {
        "model": modelo,
        "max_tokens": 4000,
        "system": [
            {"type": "text", "text": f"Consulta recibida: {datetime.now().isoformat()}\n\n{INSTRUCCIONES}"},
        ],
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": f"<documento>\n{CONTRATO}\n</documento>"},
            {"type": "text", "text": pregunta, "cache_control": {"type": "ephemeral"}},
        ]}],
    }


def preguntar(client, pregunta, modelo=MODELO):
    """Devuelve la respuesta completa de la API."""
    return client.messages.create(**construir_peticion(pregunta, modelo))


def main():
    client = anthropic.Anthropic()
    for caso in PREGUNTAS:
        response = preguntar(client, caso["pregunta"])
        texto = "".join(b.text for b in response.content if b.type == "text")
        print(f"\n> {caso['pregunta']}\n{texto}")


if __name__ == "__main__":
    main()
