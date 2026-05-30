"""Aplicación Streamlit para Ames Housing Price Predictor."""
from __future__ import annotations
import logging
from typing import Any
import pandas as pd
import streamlit as st
from src.config import get_config
from src.history_service import append_history, build_history_row, build_summary, history_to_dataframe
from src.model_service import ModelBundle, load_training_data, predict_price, train_model
from src.plotting_service import plot_history_prices, plot_price_by_neighborhood
from src.unit_converter import square_meters_to_square_feet
from src.validation import HouseInput, validate_house_input

def configure_logging() -> None:
    """Configura logging básico."""
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")

@st.cache_resource(show_spinner=True)
def load_model_bundle() -> tuple[ModelBundle, pd.DataFrame]:
    """Carga datos y entrena el modelo con caché."""
    config = get_config()
    dataframe = load_training_data(config.data_path)
    bundle = train_model(dataframe, random_state=config.random_state)
    return bundle, dataframe

def initialize_state() -> None:
    """Inicializa variables de sesión."""
    if "history_rows" not in st.session_state:
        st.session_state.history_rows = []

def render_sidebar(bundle: ModelBundle) -> HouseInput:
    """Renderiza formulario lateral y devuelve HouseInput."""
    st.sidebar.header("Datos de la vivienda")
    return HouseInput(
        neighborhood=st.sidebar.selectbox("Vecindario", bundle.neighborhoods),
        gr_liv_area_m2=float(st.sidebar.number_input("Área habitable (m²)", min_value=1.0, value=150.0, step=1.0)),
        total_bsmt_m2=float(st.sidebar.number_input("Área de sótano (m²)", min_value=0.0, value=90.0, step=1.0)),
        year_built=int(st.sidebar.number_input("Año de construcción", min_value=1800, max_value=2026, value=2005)),
        overall_qual=int(st.sidebar.slider("Calidad general", min_value=1, max_value=10, value=7)),
        full_bath=int(st.sidebar.number_input("Baños completos", min_value=0, max_value=10, value=2)),
        half_bath=int(st.sidebar.number_input("Medios baños", min_value=0, max_value=10, value=1)),
        garage_cars=int(st.sidebar.number_input("Autos en garaje", min_value=0, max_value=10, value=2)),
    )

def render_prediction_result(data: HouseInput, prediction: dict[str, Any], training_data: pd.DataFrame) -> None:
    """Renderiza el resultado de la predicción."""
    st.subheader("Resultado de predicción")
    c1, c2, c3 = st.columns(3)
    c1.metric("Precio estimado", f"${prediction['price_usd']:,.2f}")
    c2.metric("Límite inferior", f"${prediction['lower_95']:,.2f}")
    c3.metric("Límite superior", f"${prediction['upper_95']:,.2f}")
    st.caption(f"Tipo de intervalo: {prediction['interval_type']}")
    m = prediction["metrics"]
    mc1, mc2, mc3 = st.columns(3)
    mc1.metric("RMSE", f"{m['rmse']:,.2f}")
    mc2.metric("MAE", f"{m['mae']:,.2f}")
    mc3.metric("R²", f"{m['r2']:.3f}")
    st.write("**Conversión de unidades**")
    st.write({"Área habitable ft²": square_meters_to_square_feet(data.gr_liv_area_m2), "Sótano ft²": square_meters_to_square_feet(data.total_bsmt_m2)})
    st.pyplot(plot_price_by_neighborhood(training_data, data.neighborhood, prediction["price_usd"]))

def render_history() -> None:
    """Renderiza historial y descarga CSV."""
    st.subheader("Historial de predicciones")
    rows = st.session_state.history_rows
    summary = build_summary(rows)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", summary["total"])
    c2.metric("Promedio", f"${summary['average_price']:,.2f}")
    c3.metric("Mínimo", f"${summary['min_price']:,.2f}")
    c4.metric("Máximo", f"${summary['max_price']:,.2f}")
    dataframe = history_to_dataframe(rows)
    if dataframe.empty:
        st.info("Aún no hay predicciones en esta sesión.")
        return
    st.dataframe(dataframe, use_container_width=True)
    st.download_button("Descargar historial CSV", dataframe.to_csv(index=False).encode("utf-8"), get_config().history_file_name, "text/csv")
    fig = plot_history_prices(dataframe)
    if fig is not None:
        st.pyplot(fig)

def main() -> None:
    """Función principal."""
    configure_logging()
    initialize_state()
    config = get_config()
    st.set_page_config(page_title=config.app_name, page_icon="🏠", layout="wide")
    st.title("🏠 Ames Housing Price Predictor")
    st.markdown("Demo Streamlit derivada del proyecto híbrido Python + R. Usa **Machine Learning Supervisado con ElasticNet** para facilitar despliegue en Streamlit Community Cloud.")
    try:
        bundle, training_data = load_model_bundle()
        house_input = render_sidebar(bundle)
        errors = validate_house_input(house_input, bundle.neighborhoods)
        if errors:
            for error in errors:
                st.error(error)
            return
        if st.sidebar.button("Estimar precio", type="primary"):
            prediction = predict_price(bundle, house_input)
            row = build_history_row(house_input, prediction)
            st.session_state.history_rows = append_history(st.session_state.history_rows, row)
            render_prediction_result(house_input, prediction, training_data)
        st.divider()
        render_history()
    except FileNotFoundError as exc:
        logging.exception("Archivo faltante: %s", exc)
        st.error(f"Archivo faltante: {exc}")
    except ValueError as exc:
        logging.exception("Error de datos: %s", exc)
        st.error(f"Error de datos: {exc}")
    except Exception as exc:
        logging.exception("Error inesperado: %s", exc)
        st.error(f"Error inesperado: {exc}")

if __name__ == "__main__":
    main()
