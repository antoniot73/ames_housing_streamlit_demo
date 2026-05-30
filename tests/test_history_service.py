"""Pruebas de historial."""
from src.history_service import append_history, build_history_row, build_summary
from src.validation import HouseInput

def test_build_history_row() -> None:
    """Verifica fila de historial."""
    data = HouseInput("North_Ames", 150.0, 90.0, 2005, 7, 2, 1, 2)
    prediction = {"price_usd": 200000.0, "lower_95": 180000.0, "upper_95": 220000.0}
    row = build_history_row(data, prediction)
    assert row["neighborhood"] == "North_Ames"
    assert row["price_usd"] == 200000.0

def test_append_history() -> None:
    """Verifica agregado sin mutación."""
    rows = []
    updated = append_history(rows, {"price_usd": 100.0})
    assert len(updated) == 1
    assert rows == []

def test_build_summary() -> None:
    """Verifica resumen."""
    summary = build_summary([{"price_usd": 100.0}, {"price_usd": 300.0}])
    assert summary["total"] == 2
    assert summary["average_price"] == 200.0
