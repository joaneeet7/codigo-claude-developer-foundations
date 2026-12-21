"""Un modelo que juzga las respuestas del asistente de soporte de Lumbre.

Uso: python juez.py
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import re

import anthropic

from evaluar import leer

MODELO = "claude-sonnet-5-6"

PROMPT = """Puntúa del 1 al 10 la calidad de esta respuesta de soporte. Contesta solo con el número.

Mensaje del cliente: {mensaje}
Respuesta: {respuesta}"""


def juzgar(client, caso):
    """Devuelve la nota del juez, del 1 al 10."""
    response = client.messages.create(
        model=MODELO,
        max_tokens=4000,
        messages=[{"role": "user", "content": PROMPT.format(**caso)}],
    )
    texto = "".join(b.text for b in response.content if b.type == "text")
    return int(re.search(r"\d+", texto).group())


def main():
    client = anthropic.Anthropic()
    notas = []
    for caso in leer("respuestas_etiquetadas.jsonl"):
        nota = juzgar(client, caso)
        notas.append(nota)
        print(f"{caso['id']}  juez: {nota:>2}   persona: {caso['humano']}")
    print(f"\nNota media del juez: {sum(notas) / len(notas):.1f}")


if __name__ == "__main__":
    main()
