"""Servicio de Machine Learning con ElasticNet."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import ElasticNet
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from src.validation import HouseInput

LOGGER = logging.getLogger(__name__)

@dataclass(frozen=True)
class ModelBundle:
    """Modelo entrenado, métricas y metadata."""
    pipeline: Pipeline
    metrics: dict[str, float]
    neighborhoods: list[str]
    residual_std: float

def load_training_data(data_path: Path) -> pd.DataFrame:
    """Carga el CSV de entrenamiento demo."""
    if not data_path.exists():
        raise FileNotFoundError(f"No existe el archivo de datos: {data_path}")
    dataframe = pd.read_csv(data_path)
    if dataframe.empty:
        raise ValueError("El archivo de datos está vacío.")
    LOGGER.info("Datos cargados: filas=%d", len(dataframe))
    return dataframe

def build_pipeline() -> Pipeline:
    """Construye pipeline de preprocesamiento y ElasticNet."""
    categorical_features = ["neighborhood"]
    numeric_features = ["gr_liv_area_m2", "total_bsmt_m2", "year_built", "overall_qual", "full_bath", "half_bath", "garage_cars"]
    preprocessor = ColumnTransformer([
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("numeric", StandardScaler(), numeric_features),
    ])
    model = ElasticNet(alpha=0.05, l1_ratio=0.5, random_state=42, max_iter=10000)
    return Pipeline([("preprocessor", preprocessor), ("model", model)])

def train_model(dataframe: pd.DataFrame, random_state: int = 42) -> ModelBundle:
    """Entrena el modelo y calcula métricas."""
    features = ["neighborhood", "gr_liv_area_m2", "total_bsmt_m2", "year_built", "overall_qual", "full_bath", "half_bath", "garage_cars"]
    X = dataframe[features]
    y = dataframe["sale_price"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=random_state)
    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    rmse = mean_squared_error(y_test, predictions) ** 0.5
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    residual_std = float((y_train - pipeline.predict(X_train)).std())
    return ModelBundle(
        pipeline=pipeline,
        metrics={"rmse": float(rmse), "mae": float(mae), "r2": float(r2)},
        neighborhoods=sorted(dataframe["neighborhood"].dropna().unique().tolist()),
        residual_std=residual_std,
    )

def house_input_to_frame(data: HouseInput) -> pd.DataFrame:
    """Convierte una entrada a DataFrame."""
    return pd.DataFrame([data.__dict__])

def predict_price(bundle: ModelBundle, data: HouseInput) -> dict[str, Any]:
    """Predice precio e intervalo empírico."""
    try:
        price = float(bundle.pipeline.predict(house_input_to_frame(data))[0])
        margin = 1.96 * bundle.residual_std
        return {
            "price_usd": round(price, 2),
            "lower_95": round(max(0.0, price - margin), 2),
            "upper_95": round(price + margin, 2),
            "interval_type": "empirical_prediction_interval_demo",
            "metrics": bundle.metrics,
        }
    except Exception as exc:
        LOGGER.exception("Error durante predicción: %s", exc)
        raise
