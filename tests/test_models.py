"""Model sanity checks for Milestone 3 (Random Forest and bias-corrected Ridge)."""
import numpy as np
import pandas as pd

from src.features import FEATURE_COLS
from src.models import BiasCorrectedRidge, ForestModel, baseline_models


def _training_frame(rows=100):
    rng = np.random.default_rng(42)
    dates = pd.date_range("2024-01-01", periods=rows, freq="D")
    df = pd.DataFrame({col: rng.uniform(0, 50, size=rows) for col in FEATURE_COLS})
    df["date"] = dates
    df["month"] = dates.month
    df["season_flag"] = dates.month.isin([10, 11, 12, 1, 2]).astype(int)
    df["target_pm25_h1"] = df["pm25"] * 0.8 + 10.0 + df["season_flag"] * 15.0
    return df


def test_default_models_include_forest_and_bias_corrected():
    names = [m.name for m in baseline_models()]
    assert "persistence" in names
    assert "climatology" in names
    assert "ridge" in names
    assert "ridge_bias_corrected" in names
    assert "random_forest" in names


def test_forest_model_predicts_non_negative():
    df = _training_frame()
    model = ForestModel().fit(df, "target_pm25_h1")
    preds = model.predict(df.head(10))
    assert len(preds) == 10
    assert np.all(preds >= 0)


def test_bias_corrected_ridge_predicts_non_negative_on_short_and_full_data():
    df = _training_frame(rows=100)
    model = BiasCorrectedRidge().fit(df, "target_pm25_h1")
    preds = model.predict(df.tail(15))
    assert len(preds) == 15
    assert np.all(preds >= 0)

    short = _training_frame(rows=20)
    short_model = BiasCorrectedRidge().fit(short, "target_pm25_h1")
    short_preds = short_model.predict(short)
    assert len(short_preds) == 20
    assert np.all(short_preds >= 0)
