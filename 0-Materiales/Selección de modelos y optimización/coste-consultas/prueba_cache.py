"""Comprueba si dos consultas seguidas pueden compartir caché, sin llamar a la API.

Uso: python prueba_cache.py
"""
from consultas import construir_peticion

PREGUNTA_A, PREGUNTA_B = "¿Cuál es la renta?", "¿Quién paga el agua?"


def bloques(peticion):
    """Aplana la petición en el orden en que se forma el prefijo: system y después mensajes."""
    system = peticion["system"]
    lista = [{"type": "text", "text": system}] if isinstance(system, str) else list(system)
    for mensaje in peticion["messages"]:
        contenido = mensaje["content"]
        lista += [{"type": "text", "text": contenido}] if isinstance(contenido, str) else list(contenido)
    return lista


def posicion(lista, texto):
    return next(i for i, b in enumerate(lista) if texto in b.get("text", ""))


a, b = bloques(construir_peticion(PREGUNTA_A)), bloques(construir_peticion(PREGUNTA_B))
instrucciones, contrato, pregunta = (posicion(a, t) for t in ("Eres el asistente de consultas", "CLÁUSULA 1.", PREGUNTA_A))

resultados = [
    ("1. Lo que va antes de la pregunta es idéntico en las dos consultas", a[:contrato + 1] == b[:contrato + 1]),
    ("2. Hay un breakpoint al final de las instrucciones", "cache_control" in a[instrucciones]),
    ("3. Hay otro al final del contrato y ninguno en la pregunta",
     "cache_control" in a[contrato] and contrato < pregunta and "cache_control" not in a[pregunta]),
]
for titulo, correcto in resultados:
    print(f"{'BIEN' if correcto else 'MAL '}  {titulo}")
print(f"\nSe cumplen {sum(c for _, c in resultados)} de 3 condiciones.")
