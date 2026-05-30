"""Graficación con matplotlib."""
from __future__ import annotations
import logging
import matplotlib.pyplot as plt
import pandas as pd
LOGGER = logging.getLogger(__name__)

def plot_price_by_neighborhood(dataframe: pd.DataFrame, neighborhood: str, price_usd: float):
    """Genera una gráfica comparativa por vecindario."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    filtered = dataframe[dataframe["neighborhood"] == neighborhood]
    if filtered.empty:
        filtered = dataframe
    ax.hist(filtered["sale_price"], bins=18, alpha=0.75)
    ax.axvline(price_usd, linestyle="--", linewidth=2)
    ax.set_title(f"Comparación de mercado — {neighborhood}")
    ax.set_xlabel("Precio de venta USD")
    ax.set_ylabel("Frecuencia")
    ax.grid(True, alpha=0.3)
    return fig

def plot_history_prices(history: pd.DataFrame):
    """Genera una gráfica del historial de precios."""
    if history.empty:
        return None
    fig, ax = plt.subplots(figsize=(8, 4.5))
    prices = pd.to_numeric(history["price_usd"], errors="coerce")
    ax.plot(range(1, len(prices) + 1), prices, marker="o")
    ax.set_title("Historial de precios estimados")
    ax.set_xlabel("Predicción")
    ax.set_ylabel("Precio USD")
    ax.grid(True, alpha=0.3)
    return fig
