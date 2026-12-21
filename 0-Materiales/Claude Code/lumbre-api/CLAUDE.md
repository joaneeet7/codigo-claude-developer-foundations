# API de pedidos de Lumbre

API interna de una tienda online de menaje. Python 3.10 o superior, sin dependencias externas.

- `src/`: el código. `tests/`: las pruebas. `migraciones/`: los cambios de la base de datos, en SQL.
- Pruebas: `python3 -m unittest discover tests`
- Las migraciones de `migraciones/` ya están aplicadas en producción. Para cambiar la base de datos se crea una migración nueva con el número siguiente.
