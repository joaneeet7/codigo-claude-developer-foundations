"""Preguntas sobre los documentos de un cliente de Brújula, una consultora.

Uso: python consultar.py "pregunta"
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import sys
from pathlib import Path

import anthropic

MODELO = "claude-haiku-5-5"
DOCUMENTOS = sorted((Path(__file__).parent / "documentos").glob("*.md"))

SYSTEM = """Eres el asistente de Brújula, una consultora. Respondes en español y en pocas frases.
Da siempre una respuesta concreta: al equipo no le sirve que le digas que no lo sabes."""


def consultar(pregunta, client=None):
    """Devuelve la respuesta como texto."""
    client = client or anthropic.Anthropic()
    textos = "\n\n".join(d.read_text(encoding="utf-8") for d in DOCUMENTOS)
    response = client.messages.create(
        model=MODELO,
        max_tokens=4000,
        system=SYSTEM,
        messages=[{"role": "user", "content": f"{textos}\n\n{pregunta}"}],
    )
    return "".join(b.text for b in response.content if b.type == "text")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python consultar.py "pregunta"')
    print(consultar(sys.argv[1]))
