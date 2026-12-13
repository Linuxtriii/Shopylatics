
import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

st.title("Customer Analytics")
st.write("Understand your customer base and buying behaviour.")

conn = get_connection()

query = """
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    c.registration_date,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.customer_name, c.city, c.registration_date
"""

df = pd.read_sql(query, conn)
conn.close()

col1, col2 = st.columns(2)

col1.metric("Total Customers", len(df))
col2.metric("Total Customer Revenue", f"₹{df['total_spent'].sum():,.2f}")

st.divider()

st.subheader("Customers by City")

city_data = df.groupby("city", as_index=False).size()

fig = px.bar(
    city_data,
    x="city",
    y="size",
    labels={"size": "Customers", "city": "City"}
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Customers by Spending")

top_customers = df.sort_values("total_spent", ascending=False).head(10)

fig2 = px.bar(
    top_customers,
    x="customer_name",
    y="total_spent",
    labels={"total_spent": "Total Spending (₹)", "customer_name": "Customer"}
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Customer Details")
st.dataframe(df, use_container_width=True)
