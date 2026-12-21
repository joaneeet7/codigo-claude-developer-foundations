"""Pasa a chat.py cinco streams grabados y comprueba qué hace, sin llamar a la API.

Uso: python prueba_stream.py
"""
import contextlib
import io
import json

import anthropic
import httpx2

from chat import responder


def bloque_texto(texto):
    return {"type": "text", "text": ""}, {"type": "text_delta", "text": texto}


def bloque_herramienta(argumentos):
    return ({"type": "tool_use", "id": "toolu_01", "name": "get_order_status", "input": {}},
            {"type": "input_json_delta", "partial_json": json.dumps(argumentos)})


def stream(bloques, stop_reason, final="message_stop"):
    """Los eventos de un mensaje. final: message_stop, error (evento de error) o corte (se cae la conexión)."""
    eventos = [{"type": "message_start", "message": {
        "id": "msg_01", "type": "message", "role": "assistant", "model": "simulado", "content": [],
        "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 50, "output_tokens": 1}}}]
    for i, (inicio, delta) in enumerate(bloques):
        eventos.append({"type": "content_block_start", "index": i, "content_block": inicio})
        eventos.append({"type": "content_block_delta", "index": i, "delta": delta})
        if final == "message_stop":
            eventos.append({"type": "content_block_stop", "index": i})
    if final == "message_stop":
        eventos.append({"type": "message_delta", "delta": {"stop_reason": stop_reason, "stop_sequence": None},
                        "usage": {"output_tokens": 40}})
        eventos.append({"type": "message_stop"})
    elif final == "error":
        eventos.append({"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}})
    cuerpo = "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in eventos)
    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, content=cuerpo.encode())


def error_400():
    return httpx2.Response(400, json={"type": "error", "error": {
        "type": "invalid_request_error", "message": "messages: petición no válida"}})


BUENA = stream([bloque_texto("Tu pedido está en reparto.")], "end_turn")

CASOS = [
    ("1. Texto y después una herramienta: la ejecuta y responde",
     [stream([bloque_texto("Voy a consultar tu pedido. "), bloque_herramienta({"order_id": "LMB-204518"})],
             "tool_use"), BUENA],
     lambda estado, texto, n: estado == "completa" and "en reparto" in texto and n == 2),
    ("2. Respuesta cortada por max_tokens: la marca como incompleta",
     [stream([bloque_texto("Para curar la sartén, primero lávala y")], "max_tokens")],
     lambda estado, texto, n: estado == "incompleta"),
    ("3. Error a mitad del stream: descarta lo parcial y reintenta",
     [stream([bloque_texto("Texto a medias")], None, final="error"), BUENA],
     lambda estado, texto, n: estado == "completa" and "a medias" not in texto and n == 2),
    ("4. Conexión caída, sin message_stop: descarta lo parcial y reintenta",
     [stream([bloque_texto("Texto a medias")], None, final="corte"), BUENA],
     lambda estado, texto, n: estado == "completa" and "a medias" not in texto and n == 2),
    ("5. Petición no válida (400): no reintenta",
     [error_400(), BUENA],
     lambda estado, texto, n: estado == "error" and n == 1),
]


def main():
    aciertos = 0
    for titulo, respuestas, es_correcto in CASOS:
        pendientes, recibidas = list(respuestas), []

        def servir(peticion):
            recibidas.append(peticion)
            return pendientes.pop(0) if pendientes else error_400()

        client = anthropic.Anthropic(api_key="simulada", max_retries=0,
                                     http_client=httpx2.Client(transport=httpx2.MockTransport(servir)))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                estado, texto = responder("¿Dónde está mi pedido LMB-204518?", client=client)
            detalle = f"estado = {estado}, peticiones = {len(recibidas)}, texto = {texto!r}"
            correcto = es_correcto(estado, texto, len(recibidas))
        except Exception as error:
            detalle, correcto = f"el programa se ha caído: {type(error).__name__}", False
        aciertos += correcto
        print(f"{'BIEN' if correcto else 'MAL '}  {titulo}\n      {detalle}")
    print(f"\nFuncionan {aciertos} de {len(CASOS)} casos.")


if __name__ == "__main__":
    main()
