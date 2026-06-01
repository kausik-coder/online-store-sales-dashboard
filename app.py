import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Online Store Dashboard",
    layout="wide"
)

st.title("🛒 Online Store Sales Dashboard")

# ----------------------------
# FILE UPLOAD
# ----------------------------
uploaded_file = st.file_uploader(
    "Upload Excel or CSV File",
    type=["xlsx", "csv"]
)

if uploaded_file:

    # Read file
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("✅ File uploaded successfully!")

    # ----------------------------
    # SIDEBAR FILTER
    # ----------------------------
    st.sidebar.header("📌 Filters")

    products = st.sidebar.multiselect(
        "Select Product",
        options=df["Product"].unique(),
        default=df["Product"].unique()
    )

    filtered_df = df[df["Product"].isin(products)]

    # ----------------------------
    # KPI SECTION
    # ----------------------------
    total_sales = filtered_df["TotalPrice"].sum()
    total_orders = len(filtered_df)
    total_quantity = filtered_df["Quantity"].sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💰 Total Revenue",
            f"₹{total_sales:,.2f}"
        )

    with col2:
        st.metric(
            "📦 Total Orders",
            total_orders
        )

    with col3:
        st.metric(
            "🛒 Quantity Sold",
            total_quantity
        )

    # ----------------------------
    # TOP PRODUCT
    # ----------------------------
    top_product = (
        filtered_df.groupby("Product")["TotalPrice"]
        .sum()
        .idxmax()
    )

    st.info(f"🏆 Top Selling Product: {top_product}")

    # ----------------------------
    # DATA PREVIEW
    # ----------------------------
    st.subheader("📋 Dataset Preview")
    st.dataframe(filtered_df)

    # ----------------------------
    # REVENUE BY PRODUCT
    # ----------------------------
    st.subheader("📊 Revenue by Product")

    revenue_by_product = (
        filtered_df.groupby("Product")["TotalPrice"]
        .sum()
        .reset_index()
        .sort_values("TotalPrice", ascending=False)
    )

    fig = px.bar(
        revenue_by_product,
        x="Product",
        y="TotalPrice",
        title="Revenue by Product"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ----------------------------
    # ORDER STATUS
    # ----------------------------
    st.subheader("📦 Orders by Status")

    status_count = (
        filtered_df["OrderStatus"]
        .value_counts()
        .reset_index()
    )

    status_count.columns = ["Status", "Count"]

    fig2 = px.pie(
        status_count,
        names="Status",
        values="Count",
        title="Order Status Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)

else:
    st.info("⬆️ Upload a CSV or Excel file to begin analysis.")