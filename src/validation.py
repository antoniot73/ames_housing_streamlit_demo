"""Validación estructurada de entradas."""
from __future__ import annotations
import logging
from dataclasses import dataclass
LOGGER = logging.getLogger(__name__)

@dataclass(frozen=True)
class HouseInput:
    """Datos de entrada de una vivienda."""
    neighborhood: str
    gr_liv_area_m2: float
    total_bsmt_m2: float
    year_built: int
    overall_qual: int
    full_bath: int
    half_bath: int
    garage_cars: int

def validate_house_input(data: HouseInput, allowed_neighborhoods: list[str]) -> list[str]:
    """
    Valida reglas de negocio.

    Args:
        data: Entrada del formulario.
        allowed_neighborhoods: Vecindarios válidos.

    Returns:
        Lista de errores.
    """
    errors: list[str] = []
    if data.neighborhood not in allowed_neighborhoods:
        errors.append("El vecindario seleccionado no está disponible.")
    if data.gr_liv_area_m2 <= 0:
        errors.append("El área habitable debe ser mayor que cero.")
    if data.total_bsmt_m2 < 0:
        errors.append("El área de sótano no puede ser negativa.")
    if data.year_built < 1800 or data.year_built > 2026:
        errors.append("El año de construcción debe estar entre 1800 y 2026.")
    if data.overall_qual < 1 or data.overall_qual > 10:
        errors.append("La calidad general debe estar entre 1 y 10.")
    for label, value in {"baños completos": data.full_bath, "medios baños": data.half_bath, "autos en garaje": data.garage_cars}.items():
        if value < 0 or value > 10:
            errors.append(f"El campo {label} debe estar entre 0 y 10.")
    if errors:
        LOGGER.warning("Validación fallida: %s", errors)
    return errors
