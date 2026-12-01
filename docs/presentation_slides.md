# NCR AIRWISE — Final Presentation Deck (Milestone 3)

**Course:** 2026CSAE102 — Technology and Sustainability | **Problem Bank:** SIH26082  
**Team:** Rohan Jha (S26CSEU2457), Udbhav Saxena (S26CSEU2582), Manan Jain (S26CSEU2543)

---

### Slide 1 — Title & Team
- **Title:** NCR AIRWISE: Air-Pollution–Weather Coupled Forecasting & Awareness Dashboard for Delhi-NCR
- **Team & Roles:**
  - Rohan Jha (Coordinator) — Data pipeline, AQI, features, Streamlit dashboard, testing
  - Udbhav Saxena (Data & Tech Lead) — Data licences, forecasting models, evaluation, training
  - Manan Jain (Sustainability & Docs Lead) — SDG mapping, ethics/disclaimers, documentation
- *Speaker: Rohan (20 sec)*

### Slide 2 — Problem & Sustainability Context
- Delhi-NCR faces severe winter PM2.5/PM10 episodes driven by emissions + meteorology (low wind, temperature inversions, humidity).
- **Gap:** Citizens rarely see observed pollution alongside weather context, and black-box forecasts hide uncertainty and missing-data limitations.
- **SDGs:** SDG 3 (Target 3.9: pollution-related health), SDG 11 (Target 11.6: urban air quality), SDG 13 (Target 13.3: climate/weather awareness).
- *Speaker: Manan (40 sec)*

### Slide 3 — Data Sources & Cleaning Pipeline
- **Air Quality:** 5 Delhi CPCB stations (Anand Vihar, Dwarka Sector 8, ITO, Punjabi Bagh, RK Puram), 2015–mid 2020 (Kaggle, CC0).
- **Weather:** Open-Meteo Historical API (CC BY 4.0) — temp, RH, wind speed/direction, rain.
- **Cleaning:** IST alignment, physical bounds (`PM2.5 <= 1500`), outlier flagging (`10 MAD`), `<= 3h` interpolation, `>= 18h/day` for daily means, CPCB AQI breakpoints.
- *Speaker: Udbhav (40 sec)*

### Slide 4 — Feature Engineering & Leak-Free Evaluation
- **16 Features:** PM2.5 lags (1–3d), rolling means (3d, 7d), weather + wind sin/cos, cyclical month, day of week, Oct–Feb `season_flag`.
- **Chronological Split:** 65% train → 15% validation (for 90% residual intervals) → 20% held-out test (`2019-07-23` to `2020-07-01`, includes winter 2019–20).
- **Zero-leakage guard:** Target day `d + horizon` strictly before next block boundary (verified by automated test `T4`).
- *Speaker: Udbhav (40 sec)*

### Slide 5 — Milestone 3 Model Comparison Results
5-station average on held-out test period (RMSE / MAE in µg/m³):
| Horizon | Best Model | RMSE | MAE | POD (Very Poor+) |
| --- | --- | --- | --- | --- |
| 1 day | **Ridge** (vs Persistence 50.7, RF 53.1) | **48.4** | 30.3 | **0.951** |
| 2 days | **Ridge** (vs Bias-Corr 65.5, RF 65.8, Pers 67.8) | **60.8** | **41.0** | **0.949** |
- **Key Insight:** Ridge beats Random Forest because trees cannot extrapolate beyond training peaks (especially at Dwarka Sector 8, which has no full winter in training). Seasonal bias correction helps Anand Vihar slightly at 2d but hurts sparse stations like ITO.
- *Speaker: Udbhav (50 sec)*

### Slide 6 — Live Dashboard Walkthrough (5 Panels)
1. **Current Status:** Latest day metrics + colour-coded CPCB AQI.
2. **Trends:** Daily PM2.5 over shaded CPCB AQI bands.
3. **Pollution & Weather:** Scatter + quartile box plots + Spearman correlation (with "correlation ≠ causation" note).
4. **Forecast:** Observed (blue) vs Model prediction (red) + 90% validation-error range.
5. **About & Limits:** Data sources, metrics table, and explicit limitations.
- *Speaker: Rohan (60 sec)*

### Slide 7 — Testing, Quality & Individual Contributions
- **22 automated `pytest` tests passing** (`test_aqi.py`, `test_cleaning.py`, `test_features.py`, `test_evaluation.py`, `test_models.py`).
- **Manual tests T6–T7** verified across Anand Vihar, ITO (55.3% missing), and Dwarka Sector 8.
- Full Git commit & PR history (`PR #1–#9`) documented in `docs/contribution_log.md`.
- *Speaker: Rohan (30 sec)*

### Slide 8 — Limitations, Ethics & Future Scope
- **Ethics:** No personal data, no medical advice, clear prototype disclaimer.
- **Limitations:** Historical data ends mid-2020; PM2.5+PM10 only; reanalysis weather.
- **Next:** Live API feeds, NASA FIRMS fire-count data, and full 8-pollutant AQI.
- *Speaker: Manan (30 sec)*
