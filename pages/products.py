
import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

st.title("Product Analytics")
st.write("Analyse product performance, inventory and revenue.")

conn = get_connection()

query = """
SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.price,
    p.stock,
    COALESCE(SUM(oi.quantity), 0) AS units_sold,
    COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS revenue
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name, p.category, p.price, p.stock
"""

df = pd.read_sql(query, conn)
conn.close()

col1, col2, col3 = st.columns(3)

col1.metric("Total Products", len(df))
col2.metric("Units Sold", int(df["units_sold"].sum()))
col3.metric("Total Inventory", int(df["stock"].sum()))

st.divider()

st.subheader("Revenue by Product")

fig = px.bar(
    df.sort_values("revenue", ascending=False),
    x="product_name",
    y="revenue",
    color="category",
    labels={"revenue": "Revenue (₹)", "product_name": "Product"}
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Product Inventory")

fig2 = px.bar(
    df,
    x="product_name",
    y="stock",
    color="category",
    labels={"stock": "Available Stock", "product_name": "Product"}
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Product Details")
st.dataframe(df, use_container_width=True)

st.subheader("Low Stock Products")

low_stock = df[df["stock"] < 25]

if not low_stock.empty:
    st.dataframe(low_stock, use_container_width=True)
else:
    st.success("No low-stock products.")
