# UK Fuel Prices Analysis

An end-to-end data analysis project exploring weekly petrol and diesel prices across the United Kingdom using Python, SQL and Streamlit.

## Project Overview

This project analyses UK weekly road fuel prices from 2018 to December 2026. It explores historical price movements, compares petrol and diesel prices, examines annual trends and identifies significant changes over time.

The project demonstrates a complete data analysis workflow, from data cleaning and exploration to SQL analysis, visualisation and interactive dashboard development.

## Project Objectives

- Clean and prepare the original fuel prices dataset.
- Explore historical petrol and diesel price trends.
- Compare average prices across different years.
- Calculate the difference between petrol and diesel prices.
- Identify the highest and lowest recorded prices.
- Perform data analysis using SQL.
- Build an interactive dashboard using Streamlit.

## Tools and Technologies

- **Python:** Data cleaning, analysis and visualisation.
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Data visualisation.
- **Jupyter Notebook:** Exploratory data analysis.
- **SQLite:** Database storage and SQL queries.
- **DB Browser for SQLite:** Database management.
- **Streamlit:** Interactive dashboard.
- **Git and GitHub:** Version control and project hosting.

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
│   ├── annual_fuel_prices.csv
│   ├── annual_percentage_changes.csv
│   ├── fuel_price_summary.csv
│   ├── fuel_prices_analysis.csv
│   │
│   └── charts/
│       ├── weekly_fuel_prices.png
│       ├── annual_fuel_prices.png
│       └── diesel_petrol_gap.png
│
├── screenshots/
│   └── dashboard.png
│
├── 01_explore.ipynb
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

The dataset contains weekly UK road fuel prices, including:

- Petrol prices (pence per litre).
- Diesel prices (pence per litre).
- Petrol and diesel fuel duty.
- Petrol and diesel VAT rates.

**Period:** January 2018 – December 2026

**Records:** 469 weekly observations.

The dataset was obtained from the UK Government's Department for Energy Security and Net Zero (DESNZ).

## Key Findings

- Average petrol price: **137.57p per litre**.
- Average diesel price: **146.53p per litre**.
- Average diesel–petrol price difference: **8.96p per litre**.
- Highest recorded petrol price: **191.55p per litre** on 4 July 2022.
- Lowest recorded petrol price: **104.87p per litre** on 25 May 2020.
- Highest recorded diesel price: **200.04p per litre** on 12 October 2026.
- Lowest recorded diesel price: **111.70p per litre** on 25 May 2020.

*Note: 2026 contains partial-year data, so its annual averages should not be compared with complete years without this qualification.*

## Data Visualisations

### Weekly Petrol and Diesel Prices

![Weekly Fuel Prices](results/charts/weekly_fuel_prices.png)

### Annual Average Fuel Prices

![Annual Fuel Prices](results/charts/annual_fuel_prices.png)

### Difference Between Diesel and Petrol Prices

![Diesel Petrol Price Gap](results/charts/diesel_petrol_gap.png)

## SQL Analysis

SQL queries were used to:

- Retrieve and inspect fuel price records.
- Calculate average petrol and diesel prices.
- Identify maximum and minimum prices.
- Calculate annual average fuel prices.
- Compare the difference between petrol and diesel prices.
- Calculate year-on-year percentage changes using the `LAG()` window function.

The SQL queries are available in `sql/fuel_analysis.sql`.

## Interactive Dashboard

The project includes an interactive dashboard built with Streamlit.

![UK Fuel Prices Interactive Dashboard](screenshots/dashboard.png)

Dashboard features:

- Dataset overview and date range.
- Average petrol and diesel price metrics.
- Weekly fuel price trend chart.
- Annual average price comparison.
- Diesel–petrol price difference analysis.
- Interactive year selection.
- Year-on-year percentage changes.
- Summary statistics.
- CSV download functionality.

### Run the Dashboard Locally

1. Clone the repository:

```bash
git clone https://github.com/sup-devp/uk-fuel-prices-analysis.git
```

2. Navigate into the project folder:

```bash
cd uk-fuel-prices-analysis
```

3. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install the required packages:

```bash
pip install -r requirements.txt
```

5. Start the dashboard:

```bash
streamlit run app.py
```

## Data Source and Attribution

Source: [UK Government – Weekly road fuel prices](https://www.gov.uk/government/statistical-data-sets/oil-and-petroleum-products-weekly-statistics)

Data is published by the Department for Energy Security and Net Zero (DESNZ).

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Author

Created as a data analytics portfolio project to demonstrate practical skills in Python, SQL, data visualisation and dashboard development.