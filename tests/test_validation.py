"""Pruebas de validación."""
from src.validation import HouseInput, validate_house_input

def test_validate_house_input_valid() -> None:
    """Verifica entrada válida."""
    data = HouseInput("North_Ames", 150.0, 90.0, 2005, 7, 2, 1, 2)
    assert validate_house_input(data, ["North_Ames"]) == []

def test_validate_house_input_invalid_year() -> None:
    """Verifica año inválido."""
    data = HouseInput("North_Ames", 150.0, 90.0, 1700, 7, 2, 1, 2)
    assert validate_house_input(data, ["North_Ames"])

def test_validate_house_input_invalid_neighborhood() -> None:
    """Verifica vecindario inválido."""
    data = HouseInput("NoExiste", 150.0, 90.0, 2005, 7, 2, 1, 2)
    assert validate_house_input(data, ["North_Ames"])
