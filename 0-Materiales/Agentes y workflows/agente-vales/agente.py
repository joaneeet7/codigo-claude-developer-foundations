"""Agente que compensa retrasos en la entrega, con el Claude Agent SDK.

Uso: python agente.py "mensaje del cliente"
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import asyncio
import sys

from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, ResultMessage, ToolUseBlock, query

from herramientas import VALES, servidor

SYSTEM = """Eres el agente de compensaciones de Lumbre, una tienda online de menaje. Respondes de tú, en español y en pocas frases.
- Consulta siempre el pedido antes de decidir.
- Si llegó con retraso, compensa al cliente con un vale de descuento.
- Los vales de más de 50 euros necesitan la aprobación de una persona."""


def crear_opciones():
    return ClaudeAgentOptions(
        model="claude-sonnet-5-6",
        system_prompt=SYSTEM,
        mcp_servers={"lumbre": servidor},
        allowed_tools=["consultar_pedido", "emitir_vale"],
        permission_mode="dontAsk",  # lo que no está aprobado se deniega, sin preguntar
        setting_sources=[],         # no carga la configuración de Claude Code de tu máquina
        max_turns=10,
    )


async def main(mensaje):
    async for message in query(prompt=mensaje, options=crear_opciones()):
        if isinstance(message, AssistantMessage):
            for bloque in message.content:
                if isinstance(bloque, ToolUseBlock):
                    print(f"  -> {bloque.name}({bloque.input})")
        elif isinstance(message, ResultMessage):
            print(f"\nRespuesta del agente:\n{message.result}")
    print(f"\nVales emitidos: {VALES}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python agente.py "mensaje del cliente"')
    asyncio.run(main(sys.argv[1]))
