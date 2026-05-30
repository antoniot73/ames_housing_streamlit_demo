"""Configuración central de la app."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class AppConfig:
    """Configuración inmutable de la aplicación."""
    app_name: str
    data_path: Path
    random_state: int
    history_file_name: str

def get_config() -> AppConfig:
    """Construye la configuración de la aplicación."""
    base_dir = Path(__file__).resolve().parents[1]
    return AppConfig(
        app_name="Ames Housing Price Predictor — Streamlit Demo",
        data_path=base_dir / "data" / "sample_ames_mvp.csv",
        random_state=42,
        history_file_name="historial_predicciones_streamlit.csv",
    )
