# LinkedIn Post (Ready to Copy-Paste)

Hello connections!

For the past semester, our team—**Rohan Jha**, **Udbhav Saxena**, and **Manan Jain** (Team Alchemist)—has been working on **NCR AIRWISE**, an air-pollution–weather coupled forecasting and awareness dashboard for Delhi-NCR (Problem Bank SIH26082), as part of our **2026CSAE102 Technology and Sustainability** mini-project at the **School of CSET, Bennett University**.

Air pollution in Delhi-NCR spikes severely every winter due to both emissions and meteorological conditions like low wind speed and humidity. Yet citizens rarely have simple, transparent tools that show observed air quality alongside weather context while honestly communicating forecast uncertainty.

**What we built and discovered:**
- Coupled 5+ years (2015 to mid-2020) of hourly CPCB PM2.5/PM10 data across five Delhi stations (Anand Vihar, Dwarka Sector 8, ITO, Punjabi Bagh, and RK Puram) with Open-Meteo historical weather data, aligned to IST and scored using CPCB AQI breakpoints.
- Evaluated five models (Persistence, Climatology, Ridge Regression, Seasonal Bias-Corrected Ridge, and Random Forest) on a strict, leak-free chronological split covering winter 2019–20, with 90% empirical forecast intervals from validation errors.
- **Key insight:** Linear **Ridge regression** outperformed Random Forest at every station (5-station average RMSE: **48.4 µg/m³** at 1 day and **60.8 µg/m³** at 2 days, catching **95%** of Very Poor+ days), because tree ensembles cannot extrapolate beyond peak values seen in training—especially at stations with shorter histories like Dwarka Sector 8.
- Built an interactive Streamlit dashboard that keeps **Observed data (blue)** visibly separate from **our team's model predictions (red)**, aligns with **SDG 3, SDG 11, and SDG 13**, and passes **22 automated tests**.

We are grateful to our faculty coordinators and mentors at the **School of CSET, Bennett University** and **Bennett University** for their guidance throughout Milestones 1, 2, and 3.

Check out the full code, documentation, and results on GitHub: https://github.com/ROHAN-BIT001/NCR-airwise

All suggestions and feedback are welcome!

#TechnologyAndSustainability #BennettUniversity #SchoolOfCSET #AirQuality #DelhiNCR #DataScience #Sustainability #SDG3 #SDG11 #SDG13 #Python #Streamlit
