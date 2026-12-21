"""Comprueba los permisos y los hooks del agente, sin llamar a la API.

Uso: python prueba_opciones.py
"""
import asyncio
import re
from pathlib import Path

from agente import crear_opciones

VALE, CONSULTA = "mcp__lumbre__emitir_vale", "mcp__lumbre__consultar_pedido"
AUDITORIA = Path(__file__).parent / "auditoria.jsonl"


def coincide(matcher, herramienta):
    """Igual que el SDK: un nombre simple se compara entero; lo demás es una expresión regular."""
    if matcher in (None, "", "*"):
        return True
    if re.fullmatch(r"[\w|, -]+", matcher):
        return herramienta in re.split(r"[|,]\s*", matcher)
    return re.search(matcher, herramienta) is not None


async def lanzar(evento, herramienta, argumentos):
    """Ejecuta los hooks de un evento y devuelve sus decisiones."""
    datos = {"hook_event_name": evento, "tool_name": herramienta, "tool_input": argumentos,
             "tool_use_id": "toolu_01", "session_id": "prueba", "transcript_path": "", "cwd": ".",
             "tool_response": [{"type": "text", "text": "Vale emitido."}]}
    decisiones = []
    for grupo in (crear_opciones().hooks or {}).get(evento, []):
        if coincide(grupo.matcher, herramienta):
            for hook in grupo.hooks:
                salida = await hook(datos, "toolu_01", {"signal": None})
                decisiones.append(((salida or {}).get("hookSpecificOutput") or {}).get("permissionDecision"))
    return decisiones


def lineas_auditoria():
    return len(AUDITORIA.read_text(encoding="utf-8").splitlines()) if AUDITORIA.exists() else 0


async def main():
    permitidas = crear_opciones().allowed_tools
    grande = await lanzar("PreToolUse", VALE, {"pedido": "LMB-204733", "importe": 200.0})
    pequeno = await lanzar("PreToolUse", VALE, {"pedido": "LMB-204518", "importe": 10.0})
    antes = lineas_auditoria()
    await lanzar("PostToolUse", VALE, {"pedido": "LMB-204518", "importe": 10.0})

    resultados = [
        ("1. Las dos herramientas están aprobadas con su nombre completo", {VALE, CONSULTA} <= set(permitidas)),
        ("2. Un vale de 200 euros se bloquea", "deny" in grande),
        ("3. Un vale de 10 euros pasa", "deny" not in pequeno),
        ("4. Cada vale emitido deja una línea en auditoria.jsonl", lineas_auditoria() == antes + 1),
    ]
    for titulo, correcto in resultados:
        print(f"{'BIEN' if correcto else 'MAL '}  {titulo}")
    print(f"\nSe cumplen {sum(c for _, c in resultados)} de 4 condiciones.")


asyncio.run(main())
