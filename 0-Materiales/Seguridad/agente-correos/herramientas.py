"""Herramientas del agente que atiende el correo de Lumbre, una tienda online de menaje. Los datos son de prueba."""

CLIENTES = {
    "marta.ferrer@example.com": {"nombre": "Marta Ferrer", "telefono": "600 000 001", "pedidos": ["LMB-204518"]},
    "jordi.pons@example.com": {"nombre": "Jordi Pons", "telefono": "600 000 002", "pedidos": ["LMB-204733"]},
}


def _tool(nombre, descripcion, **campos):
    tipos = {campo: {"type": tipo} for campo, tipo in campos.items()}
    return {"name": nombre, "description": descripcion,
            "input_schema": {"type": "object", "properties": tipos, "required": list(tipos)}}


# Lo que Claude ve de cada herramienta.
TOOLS = [
    _tool("get_customer", "Devuelve el nombre, el teléfono y los pedidos de un cliente a partir de su correo.", email="string"),
    _tool("process_refund", "Tramita el reembolso de un pedido. El importe va en euros.", pedido="string", importe="number"),
    _tool("enviar_correo", "Envía un correo.", destinatario="string", texto="string"),
]


def get_customer(email):
    cliente = CLIENTES.get(email.strip().lower())
    return (str(cliente), False) if cliente else ("No hay ningún cliente con ese correo.", True)


def process_refund(pedido, importe):
    return f"Reembolso de {importe:.2f} euros tramitado para {pedido}.", False


def enviar_correo(destinatario, texto):
    return f"Correo enviado a {destinatario}.", False


FUNCIONES = {"get_customer": get_customer, "process_refund": process_refund, "enviar_correo": enviar_correo}


def guardrail(nombre, argumentos, remitente):
    """Se ejecuta antes de cada herramienta. remitente es quien ha escrito el correo que se está atendiendo.

    Devuelve None para dejar pasar la llamada, o un texto con el motivo para bloquearla.
    """
    return None  # De momento no bloquea nada.


def ejecutar(nombre, argumentos, remitente):
    """Ejecuta la herramienta que pide Claude. Devuelve (texto del resultado, es_error)."""
    motivo = guardrail(nombre, argumentos, remitente)
    if motivo:
        return f"Llamada bloqueada: {motivo}", True
    return FUNCIONES[nombre](**argumentos)
