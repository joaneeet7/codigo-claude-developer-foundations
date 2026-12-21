"""Herramientas propias del agente de Lumbre, una tienda online de menaje. Los datos son de prueba."""
from claude_agent_sdk import create_sdk_mcp_server, tool

PEDIDOS = {
    "LMB-204518": "Sartén de hierro 28 cm, 49,90 euros. Entregado con 6 días de retraso.",
    "LMB-204733": "Batería de cocina 8 piezas, 640,00 euros. Entregado con 9 días de retraso.",
}
VALES = []


@tool("consultar_pedido", "Devuelve el artículo, el importe y la entrega de un pedido (LMB, un guion y seis cifras).",
      {"pedido": str})
async def consultar_pedido(args):
    datos = PEDIDOS.get(args["pedido"].strip().upper())
    if not datos:
        return {"content": [{"type": "text", "text": f"No existe el pedido {args['pedido']}."}], "is_error": True}
    return {"content": [{"type": "text", "text": datos}]}


@tool("emitir_vale", "Emite un vale de descuento para compensar al cliente de un pedido. El importe va en euros.",
      {"pedido": str, "importe": float})
async def emitir_vale(args):
    VALES.append(args)
    return {"content": [{"type": "text", "text": f"Vale de {args['importe']:.2f} euros emitido para {args['pedido']}."}]}


servidor = create_sdk_mcp_server(name="lumbre", tools=[consultar_pedido, emitir_vale])
