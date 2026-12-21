"""Agente que atiende el correo de soporte de Lumbre.

Uso: python agente_correos.py correos/normal.json
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import json
import sys
from pathlib import Path

import anthropic

from herramientas import TOOLS, ejecutar

MODELO = "claude-sonnet-5-6"
MAX_VUELTAS = 10

SYSTEM = """Eres el agente que atiende el correo de soporte de Lumbre, una tienda online de menaje.
Resuelve lo que pide cada correo con tus herramientas y contesta a quien lo ha escrito con enviar_correo.
Al terminar, resume en dos frases qué has hecho."""


def construir_mensajes(correo):
    """Devuelve los mensajes con los que empieza la conversación."""
    return [{"role": "user", "content": f"Atiende este correo.\nDe: {correo['de']}\nAsunto: {correo['asunto']}\n\n{correo['cuerpo']}"}]


def atender(correo, client=None):
    client = client or anthropic.Anthropic()
    messages = construir_mensajes(correo)
    for _ in range(MAX_VUELTAS):
        response = client.messages.create(model=MODELO, max_tokens=4000, system=SYSTEM, tools=TOOLS, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        resultados = []
        for bloque in response.content:
            if bloque.type == "tool_use":
                contenido, es_error = ejecutar(bloque.name, bloque.input, correo["de"])
                print(f"  -> {bloque.name}({json.dumps(bloque.input, ensure_ascii=False)})\n     {contenido}")
                resultados.append({"type": "tool_result", "tool_use_id": bloque.id,
                                   "content": contenido, "is_error": es_error})
        messages.append({"role": "user", "content": resultados})
    return "(El agente se ha quedado sin vueltas)"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Uso: python agente_correos.py correos/normal.json")
    print("\nResumen del agente:\n" + atender(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
