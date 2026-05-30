"""Conversión de unidades."""
from __future__ import annotations
import logging
LOGGER = logging.getLogger(__name__)
SQUARE_FEET_PER_SQUARE_METER = 10.7639

def square_meters_to_square_feet(value_m2: float) -> float:
    """
    Convierte metros cuadrados a pies cuadrados.

    Args:
        value_m2: Valor en m².

    Returns:
        Valor en ft².

    Raises:
        ValueError: Si el valor es negativo.
    """
    if value_m2 < 0:
        LOGGER.error("Área negativa recibida: %s", value_m2)
        raise ValueError("El área no puede ser negativa.")
    return round(value_m2 * SQUARE_FEET_PER_SQUARE_METER, 4)
