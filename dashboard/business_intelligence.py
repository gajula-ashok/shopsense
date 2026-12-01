import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="ShopSense Business Intelligence", layout="wide")
st.title("ShopSense Business Intelligence (100k Transactions)")

df = pd.read_csv("data/transactions_100k.csv", low_memory=False)
vendor_sales = (
    df.groupby("vendor", as_index=False)["sales"]
    .sum()
    .rename(columns={"sales": "total_sales"})
    .sort_values("total_sales", ascending=False)
)

top_n = st.slider("Top Vendors to Display", min_value=5, max_value=50, value=15, step=5)
filtered = vendor_sales.head(top_n)

fig = px.bar(
    filtered,
    x="vendor",
    y="total_sales",
    title=f"Top {top_n} Vendors by Total Sales",
    labels={"vendor": "Vendor ID", "total_sales": "Total Sales ($)"},
)
st.plotly_chart(fig, use_container_width=True)
