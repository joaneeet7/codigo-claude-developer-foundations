"""Chat de soporte de Lumbre con la respuesta en streaming.

Uso: python chat.py "mensaje del cliente" [max_tokens]
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import sys

import anthropic

from pedidos import TOOLS, ejecutar

MODELO = "claude-haiku-5-5"

SYSTEM = """Eres el asistente de soporte de Lumbre, una tienda online de menaje. Respondes de tú y en español.
Antes de usar una herramienta, avisa al cliente con una frase corta."""


def responder(mensaje, max_tokens=4000, client=None):
    """Muestra la respuesta según llega. Devuelve (estado, texto)."""
    client = client or anthropic.Anthropic()
    messages = [{"role": "user", "content": mensaje}]
    texto = ""

    eventos = client.messages.create(
        model=MODELO,
        max_tokens=max_tokens,
        system=SYSTEM,
        tools=TOOLS,
        messages=messages,
        stream=True,
    )
    for evento in eventos:
        if evento.type == "content_block_delta" and evento.delta.type == "text_delta":
            print(evento.delta.text, end="", flush=True)
            texto += evento.delta.text
        elif evento.type == "content_block_stop":
            # Se ha cerrado el bloque: damos la respuesta por terminada.
            break

    print()
    return "completa", texto


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python chat.py "mensaje del cliente" [max_tokens]')
    limite = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    estado, _ = responder(sys.argv[1], limite)
    print(f"\n[estado: {estado}]")
