import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

st.set_page_config(
    page_title="Shoplytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Shoplytics")
st.caption("E-Commerce Sales Intelligence Dashboard")

try:
    conn = get_connection()

    query = """
    SELECT
        o.order_id,
        o.order_date,
        o.order_status,
        c.customer_name,
        c.city,
        p.product_name,
        p.category,
        oi.quantity,
        oi.unit_price,
        oi.quantity * oi.unit_price AS revenue
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    """

    df = pd.read_sql(query, conn)
    conn.close()

    df["order_date"] = pd.to_datetime(df["order_date"])

    st.sidebar.header("Dashboard Filters")

    statuses = ["All"] + sorted(df["order_status"].dropna().unique().tolist())

    selected_status = st.sidebar.selectbox(
        "Order Status",
        statuses
    )

    start_date = df["order_date"].min().date()
    end_date = df["order_date"].max().date()

    selected_dates = st.sidebar.date_input(
        "Select Date Range",
        value=(start_date, end_date)
    )

    filtered_df = df.copy()

    if selected_status != "All":
        filtered_df = filtered_df[
            filtered_df["order_status"] == selected_status
        ]

    if len(selected_dates) == 2:
        filtered_df = filtered_df[
            (filtered_df["order_date"].dt.date >= selected_dates[0]) &
            (filtered_df["order_date"].dt.date <= selected_dates[1])
        ]

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"₹{filtered_df['revenue'].sum():,.2f}"
    )

    col2.metric(
        "Total Orders",
        filtered_df["order_id"].nunique()
    )

    col3.metric(
        "Total Customers",
        filtered_df["customer_name"].nunique()
    )

    col4.metric(
        "Units Sold",
        int(filtered_df["quantity"].sum())
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Revenue by Category")

        category_data = (
            filtered_df.groupby("category", as_index=False)["revenue"].sum()
        )

        fig1 = px.pie(
            category_data,
            names="category",
            values="revenue",
            hole=0.4
        )

        st.plotly_chart(fig1, use_container_width=True)

    with right:
        st.subheader("Revenue by Product")

        product_data = (
            filtered_df.groupby("product_name", as_index=False)["revenue"].sum()
        )

        fig2 = px.bar(
            product_data,
            x="product_name",
            y="revenue"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Sales Trend")

    daily_data = (
        filtered_df.groupby("order_date", as_index=False)["revenue"].sum()
    )

    fig3 = px.line(
        daily_data,
        x="order_date",
        y="revenue",
        markers=True
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Recent Sales Records")
    st.dataframe(filtered_df, use_container_width=True)

except Exception as e:
    st.error(f"Something went wrong: {e}")
