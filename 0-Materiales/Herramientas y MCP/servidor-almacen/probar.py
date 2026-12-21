"""Cliente MCP mínimo: enseña lo que ofrece el servidor, sin usar Claude.

Uso: python probar.py                       lista tools, resources y prompts
     python probar.py consultar_stock '{}'  llama a una tool y mide su respuesta
"""
import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

SERVIDOR = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).parent / "servidor_almacen.py")])


async def main():
    async with Client(SERVIDOR) as client:
        if len(sys.argv) > 1:
            argumentos = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
            resultado = await client.call_tool(sys.argv[1], argumentos)
            texto = "\n".join(b.text for b in resultado.content if b.type == "text")
            print(texto[:600] + (" [...]" if len(texto) > 600 else ""))
            print(f"\nLa respuesta ocupa {len(texto):,} caracteres. is_error = {resultado.is_error}".replace(",", "."))
            return
        tools = (await client.list_tools()).tools
        resources = (await client.list_resources()).resources
        prompts = (await client.list_prompts()).prompts
        print("TOOLS     (las llama el modelo): ", [t.name for t in tools])
        print("RESOURCES (los añade la app):    ", [str(r.uri) for r in resources])
        print("PROMPTS   (los elige la persona):", [p.name for p in prompts])


if __name__ == "__main__":
    asyncio.run(main())
