"""Mide el clasificador de mensajes de soporte de Lumbre contra un golden set. No llama a la API.

Uso: python evaluar.py v1     (o v2: cada una es una versión del prompt)
"""
import json
import sys
from pathlib import Path

DATOS = Path(__file__).parent / "datos"


def leer(nombre):
    return [json.loads(linea) for linea in (DATOS / nombre).read_text(encoding="utf-8").splitlines()]


def cargar(version):
    """Une cada caso del golden set con lo que predijo esa versión."""
    predicciones = {p["id"]: p["categoria"] for p in leer(f"predicciones_{version}.jsonl")}
    return [{**caso, "prediccion": predicciones[caso["id"]]} for caso in leer("golden.jsonl")]


def main(version):
    casos = cargar(version)
    aciertos = sum(c["prediccion"] == c["categoria"] for c in casos)
    print(f"{version}: {aciertos} de {len(casos)} aciertos ({aciertos / len(casos):.0%})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "v1")
