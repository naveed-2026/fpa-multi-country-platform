# FPA Multi-Country Financial Planning Platform

Multi-country FP&A automation project with SQL, Python, Power BI and Tableau. Uses public data (Kaggle Microsoft Financial Sample) and simulated data for planning.

## Dashboards
- Power BI CFO dashboard: powerbi/fpa_dashboard.pbix (KPI cards, country and product charts, monthly trend, slicers).
- Tableau Public dashboard: https://public.tableau.com/app/profile/muhammad.naveed7311/viz/FPA_CFO_Dashboard/Sheet2

## Data Sources
- Financial sample dataset: Kaggle, uploaded by MARIAM RASAQ (original Microsoft Financial Sample), Apache 2.0 license.
- Time period: 2013 to 2014. Currency: USD.

## Real vs Simulated Data
- Real data (imported): Canada, France, Germany, Mexico, United States. 700 rows.
- Simulated data: Netherlands, Spain, Italy. 420 rows, generated in Python from Germany and France rows with ±10% variation.
- Actual split: 420 of 1,120 rows (about 37.5%) are simulated. This differs from the 80/20 target.

## Key Results
- Total Sales: 186.33M. Total Profit: 28.16M. Profit Margin: 15.11%.
- Forecast (Jan to Jun 2015, linear trend): about 14.8M to 16.7M per month.
- Budget variance uses a simulated budget (country average, ±5%), so flags are for demonstration only.
- Alerts: no CRITICAL alerts. Warnings for budget shortfalls and negative profit rows.

## Power BI vs Tableau
- Power BI: stronger data modelling (star schema, DAX measures), good for finance reporting inside Microsoft tools.
- Tableau: strong visual exploration, simple drag-and-drop charts, easy public sharing.

## Scope and Limitations
- Europe focus: Germany, France, Netherlands, Spain, Italy.
- Canada, Mexico and United States are real but out of scope for the European analysis.
- Date range is short (2 years), so forecasting is limited.
- Budget and forecast are planning assumptions, not real company figures.
- Simulated data is for demonstration only, not real financial results.
- Power Automate email alerts are not implemented (optional).

## Project Structure
- `data/raw`: original dataset
- `data/clean`: cleaned and simulated CSVs
- `docs`: data notes
- `python`: cleaning, simulation, forecast, budget, alerts and PDF report scripts
- `reports`: CFO PDF report and alerts file
- `sql`: database setup and queries
- `powerbi`: Power BI model and dashboard

## How to Run (order)
1. `check_data.py`
2. `clean_pipeline.py`
3. `simulate_data.py`
4. `forecast_anomaly.py`
5. `budget_vs_actual.py`
6. `alerts.py`
7. `cfo_report.py`

## Status
Day 1 to 10 complete: data setup, SQL database, Python pipeline, Power BI model and dashboard, Tableau dashboard, forecast and budget scripts, PDF report and alerts.
