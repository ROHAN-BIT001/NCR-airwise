# NCR AIRWISE: Air-Pollution–Weather Coupled Forecasting & Awareness Dashboard for Delhi-NCR

**Final Project Report (Milestone 3)**  
**Course:** 2026CSAE102 — Technology and Sustainability (B.Tech I Year, Semester I | MDC)  
**Institution:** Bennett University  
**Problem Bank Reference:** SIH26082 — *Air-Pollution–Weather Coupled Forecasting System (Delhi-NCR Focus)*  
**Submission Date:** 30 November 2026  
**Repository:** https://github.com/ROHAN-BIT001/NCR-airwise

---

## Front Matter

### Team Details
| Name | Enrollment No. | Role & Primary Contributions |
| --- | --- | --- |
| **Rohan Jha** | S26CSEU2457 | Coordinator — Data pipeline (`prepare_kaggle.py`, `data_loading.py`, `fetch_weather.py`, `cleaning.py`, `aqi.py`, `features.py`, `build_dataset.py`), Streamlit dashboard shell and panels, automated & manual tests, test log, README, synopsis, and contribution log. |
| **Udbhav Saxena** | S26CSEU2582 | Data & Technology Lead — Data source and licence verification (`docs/data_sources.md`), forecasting models (`src/models.py`), chronological evaluation (`src/evaluate.py`), training pipeline (`src/train_baselines.py`), and evaluation tests (`tests/test_evaluation.py`). |
| **Manan Jain** | S26CSEU2543 | Sustainability & Documentation Lead — Milestone 1 sustainability and SDG mapping, dashboard wording and disclaimers (`app/text.py`), requirements, and final documentation. |

### Declaration
We declare that this project report and the accompanying software prototype represent our own team's analysis, implementation, testing, and documentation for 2026CSAE102. All external datasets, libraries, APIs, and literature sources are explicitly acknowledged. AI assistance (Claude / Antigravity) was used for Git/GitHub guidance, code review, and drafting support; all code, tests, and real-data runs were executed and verified by the team.

### Acknowledgement
We thank our course faculty coordinators (Dr. Indrajeet Gupta and Dr. Saurabh Mittal) and Bennett University for the structured Problem Bank and milestone framework. We also acknowledge the Central Pollution Control Board (CPCB), Rohan Rao (Kaggle dataset compiler), and Open-Meteo for making public environmental data accessible.

### Executive Summary
Delhi-NCR experiences recurring severe PM2.5 and PM10 pollution episodes driven by both emissions and meteorological conditions such as wind speed, relative humidity, and temperature. **NCR AIRWISE** is a transparent, open-source student prototype that couples public CPCB air-quality observations with Open-Meteo historical weather data across five Delhi monitoring stations (Anand Vihar, Dwarka Sector 8, ITO, Punjabi Bagh, and RK Puram; 2015 to mid-2020). It provides a five-panel Streamlit dashboard that keeps observed data visually separate from the team's 1–2 day PM2.5 forecasts and 90% validation-error uncertainty ranges. Five forecasting models—Persistence, Climatology, Ridge Regression, Seasonal Bias-Corrected Ridge, and Random Forest—were evaluated on a strict chronological split (training → 15% validation → 20% held-out test including winter 2019–20). Ridge regression achieved the lowest 5-station average RMSE at both horizons (**48.4 µg/m³** at 1 day; **60.8 µg/m³** at 2 days) and high Very Poor+ detection (**POD = 0.95**). All **22 automated tests** pass.

### Table of Contents
1. Chapter 1 — Introduction
2. Chapter 2 — Literature / Existing Work
3. Chapter 3 — Problem & Requirement Analysis
4. Chapter 4 — Proposed Solution & Design
5. Chapter 5 — Implementation
6. Chapter 6 — Testing & Demonstration
7. Chapter 7 — Results & Discussion
8. Chapter 8 — Sustainability / Business / Research Contribution
9. Chapter 9 — Conclusion & Future Scope
10. References
11. Appendices

---

## Chapter 1 — Introduction

### 1.1 Background & Context
Air pollution in the National Capital Region (Delhi-NCR) is a persistent public-health and environmental sustainability challenge, particularly during post-monsoon and winter months (October–February) when low wind speeds, shallow boundary layers, and regional biomass burning trap particulate matter (PM2.5 and PM10) near the surface.

### 1.2 Motivation
While official agencies publish air-quality indices and forecasts, citizens and students often lack simple, transparent tools that show *observed* pollution alongside *weather context* and clearly explain forecast uncertainty without overclaiming accuracy.

### 1.3 Project Objectives
1. Build a reproducible data pipeline coupling hourly CPCB pollutant readings with Open-Meteo weather data aligned in IST.
2. Compute daily CPCB AQI values and categories transparently from PM2.5 and PM10 breakpoints.
3. Engineer leak-free lag, rolling, weather, and calendar features for 1-day and 2-day PM2.5 forecasting.
4. Train and compare baseline and Milestone 3 models (Persistence, Climatology, Ridge, Bias-Corrected Ridge, Random Forest) on a strict chronological split with empirical 90% forecast intervals.
5. Deliver an interactive Streamlit dashboard that separates observed data from model predictions and states clear disclaimers and limitations.

---

## Chapter 2 — Literature / Existing Work

### 2.1 Existing Systems & Evidence
- **CPCB / SAFAR / AQEWS (IMD-IITM):** Official operational systems in India providing city- and station-level AQI monitoring and numerical-weather/chemical-transport forecasts.
- **CEEW Issue Brief (Ignatious & Rafiuddin, 2025), *How Well Can Delhi Predict Air Quality?*:** Highlights challenges in data accessibility, station-level missingness, and seasonal under-prediction during severe winter episodes.
- **IMD Air-Quality Forecasting SOP & 2024 Lancet Planetary Health Multi-City PM2.5 Mortality Study:** Establish the public-health urgency of PM2.5 exposure and standard evaluation practices (RMSE, MAE, POD, FAR).

### 2.2 Gap Analysis
| Existing Gap | How NCR AIRWISE Addresses It |
| --- | --- |
| Citizens rarely see pollution and weather side-by-side with statistical context | Dedicated Trends and Pollution-Weather panels with Spearman rank correlation |
| Black-box forecasts hide uncertainty and data gaps | Explicit 90% residual intervals, `missing_report.csv`, and clear UI disclaimers |
| Risk of data leakage in student ML notebooks | Strict chronological `train / val / test` split with target-horizon gap guards (`T4`) |

---

## Chapter 3 — Problem & Requirement Analysis

### 3.1 Problem Definition
Design and implement a transparent, reproducible, air-pollution–weather coupled forecasting and awareness dashboard for Delhi-NCR (SIH26082) using public historical datasets, without collecting personal data or issuing medical advice.

### 3.2 Stakeholders
- **Primary users:** Delhi-NCR students, researchers, and citizens seeking to understand air-quality trends and weather relationships.
- **Secondary stakeholders:** Faculty evaluators, civic/sustainability educators, and open-data practitioners.

### 3.3 Functional & Non-Functional Requirements
- **Data integrity:** IST timestamp alignment, physical plausibility bounds (`PM2.5 <= 1500`, `PM10 <= 2500`), short-gap interpolation (`<= 3 hours`), and minimum `18 valid hours/day` for daily means.
- **Transparency & ethics:** Visual separation between observed data (blue) and team predictions (red), no personal data collection, explicit "not an official forecast / no medical advice" warning.
- **Reproducibility:** Modular `src/` scripts, pinned `requirements.txt`, and automated `pytest` verification.

---

## Chapter 4 — Proposed Solution & Design

### 4.1 System Architecture
```
[Kaggle CPCB CSVs] ──▶ prepare_kaggle.py ──┐
                                           ├──▶ cleaning.py + aqi.py + features.py (build_dataset.py)
[Open-Meteo API]  ──▶ fetch_weather.py  ───┘           │
                                                       ▼
                                         data/processed/daily_features.csv
                                                       │
                                                       ▼
                                         train_baselines.py (models.py + evaluate.py)
                                                       │
                          ┌────────────────────────────┴────────────────────────────┐
                          ▼                                                         ▼
         metrics.csv, test_predictions.csv, latest_forecast.csv          app/streamlit_app.py (5 panels)
```

### 4.2 Design Decisions & Technology Selection
- **Python + pandas + scikit-learn:** Lightweight, reproducible tabular processing and linear/tree modelling suitable for a 1st-semester prototype without GPU dependencies.
- **Plotly + Streamlit:** Interactive charting (hover tooltips, AQI band shading, uncertainty ribbons) with clean separation of UI wording (`app/text.py`) from panel logic (`app/panels/`).
- **Chronological Split (`65% train / 15% val / 20% test`):** Prevents future leakage; validation starts `2018-11-07` and test starts `2019-07-23`, ensuring winter 2019–20 is evaluated out-of-sample.

---

## Chapter 5 — Implementation

### 5.1 Data Pipeline (`src/`)
- `src/config.py`: Central configuration for the 5 Delhi stations, column aliases, cleaning thresholds, and split fractions.
- `src/cleaning.py`: Converts timestamps to naive IST, removes impossible values, flags outliers (`> 10` robust MADs above median without deleting), interpolates gaps `<= 3h`, merges weather on `(station, datetime)`, and aggregates daily means (`>= 18` valid hours).
- `src/aqi.py`: Implements CPCB 24-hour breakpoints for PM2.5 and PM10 and assigns the six CPCB categories (`Good` to `Severe`).
- `src/features.py`: Reindexes each station to a continuous daily calendar (`asfreq("D")`) before computing lags (`1, 2, 3` days), rolling means (`3, 7` days), cyclical month features (`month_sin`, `month_cos`), `dayofweek`, `season_flag` (Oct–Feb), and targets (`target_pm25_h1`, `target_pm25_h2`).

### 5.2 Models & Evaluation (`src/models.py`, `src/evaluate.py`, `src/train_baselines.py`)
Five models are trained per station and horizon:
1. **Persistence:** $\hat{y}_{t+h} = \text{PM2.5}_t$
2. **Climatology:** Training-set monthly mean
3. **Ridge Regression (`ridge`):** `StandardScaler` + `Ridge(alpha=1.0)` over 16 features, clipped at 0
4. **Bias-Corrected Ridge (`ridge_bias_corrected`, Milestone 3):** Out-of-fold `TimeSeriesSplit` seasonal (`season_flag`) residual bias correction applied to Ridge predictions
5. **Random Forest (`random_forest`, Milestone 3):** `RandomForestRegressor(n_estimators=200, min_samples_leaf=3, random_state=42)`

90% forecast intervals are constructed from the 5th and 95th percentiles of held-out validation residuals (`residual_range`, `apply_range`).

### 5.3 Dashboard (`app/`)
1. **Panel 1 (`status.py`):** Latest available day metrics (PM2.5, AQI, temperature, wind speed) and colour-coded CPCB category.
2. **Panel 2 (`trends.py`):** Daily PM2.5 line chart over shaded CPCB AQI bands.
3. **Panel 3 (`relationships.py`):** Scatter and quartile box plots of PM2.5 vs wind speed, relative humidity, or temperature, with Spearman rank correlation.
4. **Panel 4 (`forecast.py`):** Team's 1- and 2-day forecasts with 90% range and interactive test-period comparison (`Observed` in blue vs `Model prediction` in red).
5. **Panel 5 (`about.py`):** Data sources, CPCB AQI table, held-out `metrics.csv` table, and known limitations.

---

## Chapter 6 — Testing & Demonstration

### 6.1 Automated Test Suite (`pytest`)
All **22 automated tests** pass (`python -m pytest -v`, logged in `docs/evidence/pytest_output.txt`):
- `tests/test_aqi.py` (5 tests — **T2**): PM2.5/PM10 band edges, category boundaries, missing/negative inputs, max sub-index rule.
- `tests/test_cleaning.py` (6 tests — **T1, T3**): UTC-to-IST conversion, impossible value removal, duplicate/shifted hour prevention on merge, per-station missing-share reporting, 3-hour interpolation limit, 18-hour daily threshold.
- `tests/test_features.py` (3 tests): Calendar-day lags/targets, missing-day non-skipping, past-only rolling means.
- `tests/test_evaluation.py` (5 tests — **T4**): Zero train/val/test leakage across forecast horizons, non-overlapping splits, RMSE/MAE sanity, POD/FAR calculation, non-negative intervals and coverage.
- `tests/test_models.py` (3 tests — **Milestone 3**): Default model registry, Random Forest non-negativity, Bias-Corrected Ridge on full and short datasets.

### 6.2 Manual Dashboard Verification
- **T6 (Dashboard rendering):** Verified across Anand Vihar, ITO (55.3% missing PM2.5), and Dwarka Sector 8 (short history starting Feb 2018); evidence screenshots in `docs/evidence/`.
- **T7 (Labelling & disclaimers):** Verified blue observed vs red model lines, shaded forecast intervals, and top-of-page prototype disclaimer.

---

## Chapter 7 — Results & Discussion

### 7.1 5-Station Average Performance (Test Period: 2019-07-23 to 2020-07-01)

| Horizon | Model | RMSE (µg/m³) | MAE (µg/m³) | Cat. Accuracy | POD (Very Poor+) | FAR (Very Poor+) | Range Coverage |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1 day** | **Ridge** | **48.4** | 30.3 | 0.552 | **0.951** | 0.235 | 0.902 |
| 1 day | Persistence | 50.7 | **30.0** | **0.559** | 0.834 | **0.173** | 0.921 |
| 1 day | Random Forest | 53.1 | 33.0 | 0.516 | 0.912 | 0.223 | 0.904 |
| 1 day | Bias-Corrected Ridge | 54.5 | 36.5 | 0.471 | 0.873 | 0.276 | 0.909 |
| 1 day | Climatology | 84.7 | 62.0 | 0.305 | 0.848 | 0.434 | 0.852 |
| **2 days** | **Ridge** | **60.8** | **41.0** | **0.459** | 0.949 | 0.299 | 0.876 |
| 2 days | Bias-Corrected Ridge | 65.5 | 46.5 | 0.419 | **0.960** | 0.347 | 0.882 |
| 2 days | Random Forest | 65.8 | 44.6 | 0.425 | 0.920 | 0.314 | 0.877 |
| 2 days | Persistence | 67.8 | 42.0 | 0.443 | 0.757 | **0.243** | 0.907 |
| 2 days | Climatology | 85.0 | 62.3 | 0.311 | 0.851 | 0.424 | 0.868 |

### 7.2 Key Analytical Findings
1. **Ridge vs Random Forest:** Ridge achieves the lowest RMSE at every single station and horizon. Random Forest outperforms Persistence at 2 days (65.8 vs 67.8 µg/m³) and improves Very Poor+ detection (POD 0.91–0.92 vs 0.76–0.83), but tree ensembles cannot extrapolate beyond training peak values and overfit where training winters are scarce (e.g., Dwarka Sector 8, which starts Feb 2018: RF 1-day RMSE 59.2 vs Ridge 50.9).
2. **Bias-Correction Experiment:** Out-of-fold seasonal residual correction slightly improved Anand Vihar at 2 days (RMSE 68.0 vs 68.8) but hurt stations with sparser/shifting historical regimes (e.g., ITO, where 55.3% missingness skews early folds), showing that simple additive shifts do not generalize across non-stationary records.
3. **Uncertainty Calibration:** Empirical 90% validation-residual intervals achieved **87.6%–92.1%** test coverage across the top models, closely matching the nominal 90% target.

### 7.3 Limitations
- Dataset ends in mid-2020 (latest forecast is for 1–2 July 2020, not live).
- Missingness varies widely (1.3% at Dwarka Sector 8 to 55.3% at ITO).
- AQI uses PM2.5 and PM10 only; weather is reanalysis data and observed today's weather is used rather than NWP weather forecasts.

---

## Chapter 8 — Sustainability / Business / Research Contribution

### 8.1 SDG Alignment
- **SDG 3 (Good Health and Well-being, Target 3.9):** Raises awareness of particulate-matter health risks and severe pollution episodes without overstepping into medical advice.
- **SDG 11 (Sustainable Cities and Communities, Target 11.6):** Focuses on urban air-quality monitoring and transparency across five Delhi-NCR hubs.
- **SDG 13 (Climate Action, Target 13.3):** Demonstrates how meteorological variables (wind, humidity, temperature) couple with urban air quality.

### 8.2 Responsible Technology & Ethics
- Zero personal data collected; open-source, auditable pipeline; explicit separation of observed truth from student model estimates; honest reporting of negative/mixed experimental results (RF and bias correction).

---

## Chapter 9 — Conclusion & Future Scope
NCR AIRWISE successfully demonstrates a complete, end-to-end, leak-free air-pollution–weather forecasting and awareness prototype. Ridge regression provides the strongest, most reliable baseline (48.4 µg/m³ 1-day RMSE; 95% Very Poor+ detection), while Random Forest and seasonal bias correction offer clear empirical lessons on extrapolation and data stationarity.

**Future Scope:**
1. Integrate live CPCB/Open-Meteo feeds and NWP weather forecasts (instead of persistence of today's weather).
2. Add NASA FIRMS / VIIRS fire-count data to replace the month-based `season_flag`.
3. Include NO2, SO2, CO, and O3 for full 8-pollutant CPCB AQI compliance.

---

## References
1. Central Pollution Control Board (CPCB), *National Air Quality Index (NAQI) Standards*, Government of India.
2. Rao, R. (2020), *Air Quality Data in India (2015–2020)*, Kaggle (CC0: Public Domain).
3. Open-Meteo, *Historical Weather API*, https://open-meteo.com/ (CC BY 4.0).
4. Ignatious, S. M. & Rafiuddin, M. (2025), *How Well Can Delhi Predict Air Quality?*, CEEW Issue Brief.
5. India Meteorological Department (IMD), *Air-Quality Forecasting Standard Operating Procedure*.
6. *Lancet Planetary Health* (2024), Multi-city PM2.5 mortality study in India.

---

## Appendices
- **Appendix A:** Full per-station metrics in `data/processed/metrics.csv` and `docs/data_sources.md`.
- **Appendix B:** Automated test output in `docs/evidence/pytest_output.txt` and dashboard screenshots in `docs/evidence/`.
- **Appendix C:** Individual team member contribution evidence in `docs/contribution_log.md`.
