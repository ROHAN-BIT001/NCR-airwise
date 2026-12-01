# NCR AIRWISE — 120-Second Project Demo & Explanation Video Script (Milestone 3)

**Target Duration:** ~120 seconds (strictly within the **90–150 seconds** form requirement!)  
**Presenters:** Rohan Jha, Udbhav Saxena, Manan Jain  
**Sharing:** Upload to Google Drive or unlisted YouTube, set to **"Anyone with the link can view"**.

---

### [0:00 – 0:25] Problem & Sustainability Goal (Manan Jain)
- **Visual:** Slide 1–2 (Title + Problem) or dashboard header.
- **Narration:** "Hi, we're Team Alchemist—Rohan, Udbhav, and Manan—from the School of CSET, Bennett University. For our Technology and Sustainability mini-project, we built **NCR AIRWISE**, an air-pollution and weather coupled forecasting dashboard for Delhi-NCR. Every winter, Delhi experiences severe PM2.5 spikes, yet citizens rarely see pollution alongside weather context and honest uncertainty ranges. Our project supports **SDG 3** (health awareness), **SDG 11** (sustainable cities), and **SDG 13** (climate literacy)."

### [0:25 – 0:50] Data Pipeline & Leak-Free Design (Udbhav Saxena)
- **Visual:** Architecture diagram / `src/` folder + `docs/data_sources.md`.
- **Narration:** "We coupled 2015–2020 hourly CPCB PM2.5 and PM10 readings across five Delhi stations with Open-Meteo weather data in IST. Our pipeline cleans impossible values, interpolates only short gaps up to 3 hours, computes CPCB AQI, and engineers 16 lag, rolling, weather, and calendar features. We evaluate five models on a strict chronological split covering winter 2019–20, with 90% uncertainty ranges from validation errors."

### [0:50 – 1:35] Live Dashboard Walkthrough (Rohan Jha)
- **Visual:** Screen recording of `python -m streamlit run app/streamlit_app.py`.
- **Narration:** "Here is the live Streamlit dashboard. At the top is a clear disclaimer: it is a student prototype, not an official forecast, and gives no medical advice. Panel 1 shows the latest available day's PM2.5, AQI, temperature, and wind speed. Panel 2 plots PM2.5 trends over shaded CPCB AQI bands. Panel 3 shows scatter and quartile box plots with Spearman rank correlation between PM2.5 and weather. Panel 4 separates **Observed data in blue** from **our model predictions in red**, showing 1- and 2-day forecasts with 90% confidence bands."

### [1:35 – 2:00] Milestone 3 Results & Verification (Rohan Jha)
- **Visual:** Panel 5 (`About and limits`) + terminal showing `22 passed` in `pytest`.
- **Narration:** "In Milestone 3, we compared Ridge against Random Forest and a seasonal bias-corrected Ridge experiment. Ridge achieved the lowest 5-station average RMSE—**48.4 µg/m³** at 1 day and **60.8 µg/m³** at 2 days—catching **95%** of Very Poor+ days, because tree ensembles cannot extrapolate beyond training peaks. All **22 automated tests** pass, and all code and docs are on GitHub. Thank you!"
