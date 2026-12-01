"""Forecasting models (Module 3). Every model has fit(df, target) and predict(df)."""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import TimeSeriesSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.features import FEATURE_COLS


class Persistence:
    """Forecast = today's PM2.5."""
    name = "persistence"

    def fit(self, df, target):
        return self

    def predict(self, df):
        return df["pm25"].to_numpy()


class Climatology:
    """Forecast = average target value for that calendar month in the training years."""
    name = "climatology"

    def fit(self, df, target):
        self.by_month = df.groupby("month")[target].mean()
        self.overall = df[target].mean()
        return self

    def predict(self, df):
        return df["month"].map(self.by_month).fillna(self.overall).to_numpy()


class RidgeModel:
    """Linear regression with a penalty, on lag, weather and calendar features."""
    name = "ridge"

    def fit(self, df, target):
        self.model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
        self.model.fit(df[FEATURE_COLS], df[target])
        return self

    def predict(self, df):
        return np.clip(self.model.predict(df[FEATURE_COLS]), 0, None)  # PM2.5 cannot be negative


class BiasCorrectedRidge:
    """Ridge regression with seasonal (Oct-Feb vs rest) out-of-fold residual bias correction."""
    name = "ridge_bias_corrected"

    def fit(self, df, target):
        ordered = df.sort_values("date")
        n_splits = min(5, max(2, len(ordered) // 30))
        oof_residuals = pd.Series(index=ordered.index, dtype=float)
        if len(ordered) >= 40:
            tscv = TimeSeriesSplit(n_splits=n_splits)
            for tr_idx, va_idx in tscv.split(ordered):
                fold_model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
                fold_model.fit(ordered.iloc[tr_idx][FEATURE_COLS], ordered.iloc[tr_idx][target])
                preds = np.clip(fold_model.predict(ordered.iloc[va_idx][FEATURE_COLS]), 0, None)
                oof_residuals.iloc[va_idx] = ordered.iloc[va_idx][target].to_numpy() - preds
        valid = oof_residuals.dropna()
        if len(valid) > 0:
            self.season_bias = valid.groupby(ordered.loc[valid.index, "season_flag"]).mean().to_dict()
            self.overall_bias = float(valid.mean())
        else:
            self.season_bias = {}
            self.overall_bias = 0.0

        self.model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
        self.model.fit(ordered[FEATURE_COLS], ordered[target])
        return self

    def predict(self, df):
        base = np.clip(self.model.predict(df[FEATURE_COLS]), 0, None)
        corr = df["season_flag"].map(self.season_bias).fillna(self.overall_bias).to_numpy()
        return np.clip(base + corr, 0, None)


class ForestModel:
    """Tree-based non-linear comparison model for Milestone 3."""
    name = "random_forest"

    def fit(self, df, target):
        self.model = RandomForestRegressor(n_estimators=200, min_samples_leaf=3, random_state=42)
        self.model.fit(df[FEATURE_COLS], df[target])
        return self

    def predict(self, df):
        return np.clip(self.model.predict(df[FEATURE_COLS]), 0, None)


def baseline_models(with_forest=True, with_bias_correction=True):
    models = [Persistence(), Climatology(), RidgeModel()]
    if with_bias_correction:
        models.append(BiasCorrectedRidge())
    if with_forest:
        models.append(ForestModel())
    return models
