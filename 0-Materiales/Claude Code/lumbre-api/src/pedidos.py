"""Reglas de los pedidos de Lumbre."""
ENVIO_GRATIS_DESDE = 60.0
COSTE_ENVIO = 4.95


def total_con_envio(importe):
    """Suma el envío a los pedidos que no llegan al mínimo para el envío gratis."""
    if importe >= ENVIO_GRATIS_DESDE:
        return round(importe, 2)
    return round(importe + COSTE_ENVIO, 2)
