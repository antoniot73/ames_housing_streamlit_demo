"""Servicio de historial en memoria para Streamlit."""
from __future__ import annotations
import logging
from datetime import datetime, timezone
from typing import Any
import pandas as pd
from src.validation import HouseInput
LOGGER = logging.getLogger(__name__)

def build_history_row(data: HouseInput, prediction: dict[str, Any]) -> dict[str, Any]:
    """Construye una fila de historial."""
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "neighborhood": data.neighborhood,
        "gr_liv_area_m2": data.gr_liv_area_m2,
        "total_bsmt_m2": data.total_bsmt_m2,
        "year_built": data.year_built,
        "overall_qual": data.overall_qual,
        "full_bath": data.full_bath,
        "half_bath": data.half_bath,
        "garage_cars": data.garage_cars,
        "price_usd": prediction["price_usd"],
        "lower_95": prediction["lower_95"],
        "upper_95": prediction["upper_95"],
        "model_name": "ElasticNet",
        "model_version": "streamlit-demo",
    }

def append_history(rows: list[dict[str, Any]], row: dict[str, Any]) -> list[dict[str, Any]]:
    """Agrega una fila al historial sin mutar la lista original."""
    updated_rows = rows.copy()
    updated_rows.append(row)
    LOGGER.info("Historial actualizado: total=%d", len(updated_rows))
    return updated_rows

def history_to_dataframe(rows: list[dict[str, Any]]) -> pd.DataFrame:
    """Convierte historial a DataFrame."""
    return pd.DataFrame(rows) if rows else pd.DataFrame()

def build_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Calcula KPIs básicos."""
    if not rows:
        return {"total": 0, "average_price": 0.0, "min_price": 0.0, "max_price": 0.0}
    dataframe = history_to_dataframe(rows)
    prices = pd.to_numeric(dataframe["price_usd"], errors="coerce").dropna()
    if prices.empty:
        return {"total": len(rows), "average_price": 0.0, "min_price": 0.0, "max_price": 0.0}
    return {"total": len(rows), "average_price": float(prices.mean()), "min_price": float(prices.min()), "max_price": float(prices.max())}
