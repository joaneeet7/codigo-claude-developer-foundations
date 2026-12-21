"""Pedidos de prueba de Lumbre, una tienda online de menaje, y la herramienta que los consulta."""

PEDIDOS = {
    "LMB-204518": "en reparto, llega mañana antes de las 14:00",
    "LMB-204519": "entregado el 28 de noviembre",
}

# Lo que Claude ve de la herramienta.
TOOLS = [{
    "name": "get_order_status",
    "description": "Devuelve el estado de un pedido de Lumbre. Úsala siempre que pregunten por un envío. "
                   "Si no tienes el número de pedido, pídeselo al cliente.",
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string", "description": "Número de pedido, p. ej. LMB-204518."}},
        "required": ["order_id"],
    },
}]


def ejecutar(nombre, argumentos):
    """Ejecuta la herramienta que pide Claude. Devuelve (texto del resultado, es_error)."""
    estado = PEDIDOS.get(argumentos.get("order_id", "").strip().upper())
    if not estado:
        return "No existe ese pedido. El formato es LMB, un guion y seis cifras.", True
    return f"Pedido {argumentos['order_id']}: {estado}.", False
