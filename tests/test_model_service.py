"""Pruebas del modelo."""
from pathlib import Path
from src.model_service import load_training_data, predict_price, train_model
from src.validation import HouseInput

def test_train_and_predict() -> None:
    """Verifica entrenamiento y predicción."""
    data_path = Path(__file__).resolve().parents[1] / "data" / "sample_ames_mvp.csv"
    dataframe = load_training_data(data_path)
    bundle = train_model(dataframe)
    data = HouseInput("North_Ames", 150.0, 90.0, 2005, 7, 2, 1, 2)
    prediction = predict_price(bundle, data)
    assert prediction["price_usd"] > 0
    assert prediction["upper_95"] > prediction["lower_95"]
