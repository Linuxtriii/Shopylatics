
import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

st.title("Sales Analytics")
st.write("Explore your e-commerce sales performance.")

conn = get_connection()

query = """
SELECT
    o.order_id,
    o.order_date,
    o.order_status,
    p.product_name,
    p.category,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
"""

df = pd.read_sql(query, conn)
conn.close()

df["order_date"] = pd.to_datetime(df["order_date"])

start_date = df["order_date"].min().date()
end_date = df["order_date"].max().date()

date_range = st.date_input(
    "Select date range",
    value=(start_date, end_date)
)

if len(date_range) == 2:
    filtered_df = df[
        (df["order_date"].dt.date >= date_range[0]) &
        (df["order_date"].dt.date <= date_range[1])
    ]
else:
    filtered_df = df

col1, col2 = st.columns(2)

col1.metric("Total Revenue", f"₹{filtered_df['revenue'].sum():,.2f}")
col2.metric("Total Orders", filtered_df["order_id"].nunique())

st.subheader("Revenue by Category")

category_sales = (
    filtered_df.groupby("category", as_index=False)["revenue"].sum()
)

fig = px.pie(
    category_sales,
    names="category",
    values="revenue",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Daily Revenue")

daily_sales = (
    filtered_df.groupby("order_date", as_index=False)["revenue"].sum()
)

fig2 = px.line(
    daily_sales,
    x="order_date",
    y="revenue",
    markers=True
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Sales Records")
st.dataframe(filtered_df, use_container_width=True)
