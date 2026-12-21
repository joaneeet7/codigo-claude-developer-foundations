# Claude Certified Developer – Foundations (CCDV-F)

Código y materiales de las clases prácticas del curso **[Español] Claude Certified Developer - Foundations (CCDV-F)** de Joan Amengual en Udemy.

## Estructura

Cada carpeta se organiza por sección del curso y, dentro, por práctica:

- `0-Materiales/<Sección>/<carpeta>/`: el código y los archivos de partida de la práctica.
- `1-Enunciados/<Sección>/Enunciado - <Práctica>.html`: los pasos, los prompts y los comandos de cada práctica. Se abre en el navegador y cada prompt o comando tiene un botón **Copiar** que lo copia tal cual, sin cortes de línea.

| Sección | Práctica | Carpeta |
|---|---|---|
| Aplicaciones e integración | Un chat en streaming que no se queda a medias | `chat-streaming` |
| Selección de modelos y optimización | Baja el coste sin tocar las respuestas | `coste-consultas` |
| Prompt y context engineering | Respuestas que enseñan de dónde salen | `respuestas-con-citas` |
| Herramientas y MCP | Un servidor MCP completo, del portátil al equipo | `servidor-almacen` |
| Agentes y workflows | Un agente con límites, con el Claude Agent SDK | `agente-vales` |
| Claude Code | Las normas del equipo, en un plugin | `lumbre-api` |
| Evaluación, pruebas y depuración | Una evaluación que no esconde los fallos | `evaluar-soporte` |
| Seguridad | Un correo trampa que no consigue nada | `agente-correos` |

## Cómo usar este repositorio

1. Clona el repositorio o descárgalo como ZIP desde el botón **Code**.
2. Abre en el terminal la carpeta de la práctica dentro de `0-Materiales` y sigue su enunciado.
3. Sigue la clase en vídeo y usa los archivos como punto de partida.

```bash
git clone https://github.com/joaneeet7/codigo-claude-developer-foundations.git
```

## Requisitos

- [Claude Code](https://code.claude.com) instalado y con sesión iniciada (plan de pago de Claude o cuenta de la Claude Console).
- Python 3.11 o superior (el paquete `mcp` no funciona con versiones anteriores).
- Una clave de la API de Claude para las prácticas que llaman a la API. Las llamadas consumen créditos: unos céntimos por práctica.
- Los comandos son para macOS y Linux. En Windows, usa [WSL](https://learn.microsoft.com/windows/wsl/install): dentro de WSL funcionan igual.

## Autor

**Joan Amengual** · [BlockStellart](https://blockstellart.com)
