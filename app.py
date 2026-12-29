
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(
    page_title="UK Fuel Prices Dashboard",
    page_icon="⛽",
    layout="wide"
)

# Dashboard title
st.title("⛽ UK Fuel Prices Dashboard")

# Sidebar
st.sidebar.title("About This Project")
st.sidebar.write("UK Fuel Prices Analysis")

st.sidebar.markdown("---")

st.sidebar.write("**Dataset:** GOV.UK")
st.sidebar.write("**Period:** 2018–2026")
st.sidebar.write("**Tools:** Python, Pandas, Matplotlib and Streamlit")

st.sidebar.markdown("---")
st.sidebar.caption("Created as a data analytics portfolio project.")

st.markdown("""
This dashboard analyses UK weekly petrol and diesel prices from 2018 onwards.

**Project objectives:**
- Explore historical fuel price trends.
- Compare petrol and diesel prices.
- Identify annual price changes.
- Examine the difference between petrol and diesel prices.
""")
# Load cleaned data
df = pd.read_csv("data/uk_fuel_prices_clean.csv")
df["date"] = pd.to_datetime(df["date"])

# Show dataset period
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Start Date", df["date"].min().strftime("%d %b %Y"))
col3.metric("End Date", df["date"].max().strftime("%d %b %Y"))


# Average fuel prices
st.subheader("Average Fuel Prices")

avg_petrol = df["petrol_price_pence"].mean()
avg_diesel = df["diesel_price_pence"].mean()

col1, col2 = st.columns(2)

col1.metric(
    "Average Petrol Price",
    f"{avg_petrol:.2f} pence/litre"
)

col2.metric(
    "Average Diesel Price",
    f"{avg_diesel:.2f} pence/litre"
)


# Weekly fuel price trend
st.subheader("Weekly Petrol and Diesel Prices")

fig, ax = plt.subplots(figsize=(14, 5))

ax.plot(
    df["date"],
    df["petrol_price_pence"],
    label="Petrol"
)

ax.plot(
    df["date"],
    df["diesel_price_pence"],
    label="Diesel"
)

ax.set_xlabel("Year")
ax.set_ylabel("Price (pence per litre)")
ax.legend()
ax.grid(alpha=0.3)

st.pyplot(fig)
plt.close(fig)


# Annual average fuel prices
st.subheader("Annual Average Fuel Prices")

df["year"] = df["date"].dt.year

annual_prices = (
    df.groupby("year")[
        ["petrol_price_pence", "diesel_price_pence"]
    ].mean()
)

fig, ax = plt.subplots(figsize=(12, 5))

annual_prices.plot(kind="bar", ax=ax)

ax.set_xlabel("Year")
ax.set_ylabel("Average price (pence per litre)")
ax.legend(["Petrol", "Diesel"])
ax.grid(axis="y", alpha=0.3)
plt.xticks(rotation=0)

st.pyplot(fig)
plt.close(fig)



# Diesel and petrol price difference
st.subheader("Diesel vs Petrol Price Difference")

df["price_difference"] = (
    df["diesel_price_pence"] - df["petrol_price_pence"]
)

average_difference = df["price_difference"].mean()

st.metric(
    "Average Diesel-Petrol Difference",
    f"{average_difference:.2f} pence/litre"
)

fig, ax = plt.subplots(figsize=(14, 5))

ax.plot(
    df["date"],
    df["price_difference"],
    label="Diesel minus Petrol"
)

ax.axhline(
    y=average_difference,
    linestyle="--",
    label=f"Average: {average_difference:.2f}p"
)

ax.set_xlabel("Year")
ax.set_ylabel("Price difference (pence per litre)")
ax.legend()
ax.grid(alpha=0.3)

st.pyplot(fig)
plt.close(fig)



# Interactive year filter
st.subheader("Explore Fuel Prices by Year")

available_years = sorted(df["year"].unique())

selected_year = st.selectbox(
    "Select a year",
    available_years
)

year_data = df[df["year"] == selected_year]

st.write(f"Showing fuel prices for {selected_year}")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    year_data["date"],
    year_data["petrol_price_pence"],
    label="Petrol"
)

ax.plot(
    year_data["date"],
    year_data["diesel_price_pence"],
    label="Diesel"
)

ax.set_xlabel("Date")
ax.set_ylabel("Price (pence per litre)")
ax.legend()
ax.grid(alpha=0.3)

st.pyplot(fig)
plt.close(fig)


# Fuel price statistics
st.subheader("Fuel Price Statistics")

statistics = pd.DataFrame({
    "Fuel Type": ["Petrol", "Diesel"],
    "Average Price (pence)": [
        df["petrol_price_pence"].mean(),
        df["diesel_price_pence"].mean()
    ],
    "Lowest Price (pence)": [
        df["petrol_price_pence"].min(),
        df["diesel_price_pence"].min()
    ],
    "Highest Price (pence)": [
        df["petrol_price_pence"].max(),
        df["diesel_price_pence"].max()
    ]
})

st.dataframe(
    statistics.round(2),
    width="stretch",
    hide_index=True
)

# Download cleaned fuel price data
st.subheader("Download Dataset")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Fuel Prices (CSV)",
    data=csv,
    file_name="uk_fuel_prices.csv",
    mime="text/csv"
)


# Year-on-year percentage change
st.subheader("Year-on-Year Fuel Price Changes")

annual_prices = (
    df.groupby("year")[
        ["petrol_price_pence", "diesel_price_pence"]
    ].mean()
)

annual_percentage_change = annual_prices.pct_change() * 100

fig, ax = plt.subplots(figsize=(12, 5))

annual_percentage_change.plot(kind="bar", ax=ax)

ax.axhline(y=0, linewidth=1)
ax.set_xlabel("Year")
ax.set_ylabel("Percentage change (%)")
ax.legend(["Petrol", "Diesel"])
ax.grid(axis="y", alpha=0.3)

plt.xticks(rotation=0)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Key findings
st.subheader("Key Findings")

st.markdown(f"""
- Average petrol price across the dataset: **{df["petrol_price_pence"].mean():.2f}p per litre**.
- Average diesel price across the dataset: **{df["diesel_price_pence"].mean():.2f}p per litre**.
- Diesel was, on average, **{(df["diesel_price_pence"] - df["petrol_price_pence"]).mean():.2f}p more expensive** than petrol.
- Highest recorded petrol price: **{df["petrol_price_pence"].max():.2f}p per litre**.
- Highest recorded diesel price: **{df["diesel_price_pence"].max():.2f}p per litre**.
""")

st.caption(
    "Note: 2026 contains data only up to the latest date in the dataset, "
    "so its annual average is not a full-year average."
)

