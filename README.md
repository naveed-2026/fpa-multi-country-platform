# FPA Multi-Country Financial Planning Platform

Multi-country FP&A automation project with Python, SQL, Power BI and Tableau. Uses public data (Kaggle Microsoft Financial Sample) and simulated data for planning.

## Data Sources
- Financial sample dataset: Kaggle, uploaded by MARIAM RASAQ (original Microsoft Financial Sample), Apache 2.0 license.
- Time period: 2013 to 2014. Currency: USD.

## Real vs Simulated Data
- Real data (imported): Canada, France, Germany, Mexico, United States. 700 rows.
- Simulated data: Netherlands, Spain, Italy. 420 rows, generated in Python from Germany and France rows with ±10% variation.
- Actual split: 420 of 1,120 rows (about 37.5%) are simulated. This differs from the 80/20 target.

## Scope and Limitations
- Europe focus: Germany, France, Netherlands, Spain, Italy.
- Canada, Mexico and United States are real but out of scope for the European analysis.
- Date range is short (2 years), so forecasting is limited.
- Simulated data is for demonstration only, not real financial results.

## Project Structure
- `data/raw`: original dataset
- `data/clean`: cleaned and simulated CSVs
- `docs`: data notes
- `python`: cleaning and simulation scripts
- `sql`: database setup and queries
- `powerbi`, `tableau`: dashboards (coming soon)

## Status
Day 1 to 6 complete: data setup, SQL database, Python pipeline, Power BI data model, CFO dashboard visuals, forecast and budget variance scripts.
