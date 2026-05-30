"""Pruebas de conversión."""
import pytest
from src.unit_converter import square_meters_to_square_feet

def test_square_meters_to_square_feet() -> None:
    """Verifica conversión m² a ft²."""
    assert square_meters_to_square_feet(1.0) == 10.7639

def test_square_meters_to_square_feet_negative() -> None:
    """Verifica rechazo de valores negativos."""
    with pytest.raises(ValueError):
        square_meters_to_square_feet(-1.0)
