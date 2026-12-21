"""Servidor MCP del almacén de Lumbre, una tienda online de menaje.

Lee el inventario de inventario.json. Claude Code lo arranca por stdio.
"""
import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer

CARPETA = Path(__file__).parent
INVENTARIO = json.loads((CARPETA / "inventario.json").read_text(encoding="utf-8"))

mcp = MCPServer("almacen")


@mcp.tool()
def consultar_stock() -> str:
    """Devuelve el inventario del almacén."""
    return json.dumps(INVENTARIO, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run()
