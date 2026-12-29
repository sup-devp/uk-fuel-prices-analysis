# UK Fuel Prices Analysis (2018–2026)

## Project Overview

An end-to-end data analytics project exploring weekly UK petrol and diesel prices from 2018 onwards.

The project uses Python, SQL and Streamlit to clean, analyse and visualise historical fuel price trends.

## Objectives

- Analyse historical UK petrol and diesel prices.
- Compare average prices across different years.
- Identify the highest and lowest recorded prices.
- Examine year-on-year percentage changes.
- Compare the price difference between petrol and diesel.
- Build an interactive dashboard for data exploration.

## Tools and Technologies

- **Python:** Pandas, Matplotlib
- **SQL:** SQLite
- **Dashboard:** Streamlit
- **Environment:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub

## Project Structure

```text
uk-fuel-prices-analysis/
│
├── data/
│   ├── CSV__2018_-__.csv
│   └── uk_fuel_prices_clean.csv
│
├── sql/
│   └── fuel_analysis.sql
│
├── results/
│   ├── charts/
│   ├── annual_fuel_prices.csv
│   ├── annual_percentage_changes.csv
│   ├── fuel_price_summary.csv
│   └── fuel_prices_analysis.csv
│
├── 01_explore.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## Dataset

The dataset contains weekly UK road fuel prices published by the Department for Energy Security and Net Zero (DESNZ).

- **Period:** January 2018 – December 2026
- **Records:** 469 weekly observations
- **Fuel types:** Unleaded petrol and diesel
- **Measurements:** Prices in pence per litre, fuel duty and VAT rates

The 2026 data represents a partial year.

## Key Findings

- Average petrol price: **137.57p per litre**
- Average diesel price: **146.53p per litre**
- Average diesel–petrol difference: **8.96p per litre**
- Highest recorded petrol price: **191.55p per litre**
- Highest recorded diesel price: **200.04p per litre**

## Visualisations

### Weekly Petrol and Diesel Prices

![Weekly Fuel Prices](results/charts/weekly_fuel_prices.png)

### Annual Average Fuel Prices

![Annual Fuel Prices](results/charts/annual_fuel_prices.png)

### Diesel–Petrol Price Difference

![Diesel Petrol Gap](results/charts/diesel_petrol_gap.png)

## Interactive Dashboard

The project includes a Streamlit dashboard featuring:

- Dataset overview and summary metrics
- Weekly fuel price trends
- Annual average price comparisons
- Diesel versus petrol price differences
- Interactive year selection
- Year-on-year percentage changes
- Key findings and CSV download

### Run the Dashboard Locally

Clone the repository:

```bash
git clone https://github.com/sup-devp/uk-fuel-prices-analysis.git
cd uk-fuel-prices-analysis
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run app.py
```

## SQL Analysis

SQL queries are provided in `sql/fuel_analysis.sql`, covering:

- Dataset exploration
- Average fuel prices
- Highest and lowest prices
- Annual average prices
- Diesel–petrol price differences
- Year-on-year changes
- Dates of extreme prices

## Data Source and Attribution

Source: UK Government, Department for Energy Security and Net Zero (DESNZ), Weekly Road Fuel Prices.

Data is subject to the applicable Open Government Licence. Please refer to the original publication for licensing and attribution details.

## Author

Developed as a data analytics portfolio project.
