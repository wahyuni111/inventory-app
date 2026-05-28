import streamlit as st
import pandas as pd
import plotly.express as px

# import model
from models.fast_moving import get_fast_moving_products
from models.restock_model import get_restock_products
from models.moving_average import get_average_daily_sales
from models.clustering_model import prepare_features

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data/sales_transactions.csv")
inventory_df = pd.read_csv("data/inventory_stock.csv")

# =========================
# SIDEBAR MENU
# =========================
# =========================
# SIDEBAR
# =========================

col1, col2 = st.sidebar.columns([1, 2])

with col1:
    st.image(
        "assets/logo.png",
        width=55
    )

with col2:
    st.markdown(
        """
        <h2 style='
            color:white;
            margin-top:10px;
            margin-left:-10px;
        '>
            Helptory
        </h2>
        """,
        unsafe_allow_html=True
    )

st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analytics"
    ]
)
# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.stApp {
    background-color: #f4fff4;
}

[data-testid="stSidebar"] {
    background-color: #14532d;
}

[data-testid="stSidebar"] * {
    color: white;
}

h1, h2, h3 {
    color: #14532d;
}

[data-testid="metric-container"] {
    background-color: #dcfce7;
    border: 1px solid #bbf7d0;
    padding: 15px;
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    st.title("Smart Retail Inventory Analytics")

    # =========================
    # KPI METRICS
    # =========================

    total_products = df["Product Name"].nunique()

    total_transactions = len(df)

    total_stock = inventory_df["Current Stock"].sum()

    restock_count = len(
        inventory_df[
            inventory_df["Stock Status"] == "Restock Needed"
        ]
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Products",
            total_products
        )

    with col2:
        st.metric(
            "Transactions",
            total_transactions
        )

    with col3:
        st.metric(
            "Total Stock",
            total_stock
        )

    with col4:
        st.metric(
            "Need Restock",
            restock_count
        )

    st.divider()

    # =========================
    # FAST MOVING MODEL
    # =========================

    fast_moving = get_fast_moving_products(df)

    # =========================
    # RESTOCK MODEL
    # =========================

    restock_products = get_restock_products(inventory_df)

    # =========================
    # PIE CHART CATEGORY
    # =========================

    st.subheader("Product Category Distribution")

    category_count = (
        df["Retail Category"]
        .value_counts()
        .reset_index()
    )

    category_count.columns = [
        "Category",
        "Count"
    ]

    fig_pie = px.pie(
        category_count,
        names="Category",
        values="Count",
        hole=0.4,
        color_discrete_sequence=px.colors.sequential.Greens
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

    # =========================
    # BAR CHART FAST MOVING
    # =========================

    st.subheader("Top Fast Moving Products")

    fig_bar = px.bar(
        fast_moving,
        x="Product Name",
        y="Quantity",
        color="Quantity",
        color_continuous_scale="Greens"
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

    # =========================
    # DAILY SALES TREND
    # =========================

    st.subheader("Daily Transaction Trend")

    daily_sales = (
        df.groupby("Date")["Total Amount"]
        .sum()
        .reset_index()
    )

    fig_line = px.line(
        daily_sales,
        x="Date",
        y="Total Amount"
    )

    st.plotly_chart(
        fig_line,
        use_container_width=True
    )

    # =========================
    # RESTOCK TABLE
    # =========================

    st.subheader("Restock Recommendation")

    st.dataframe(
        restock_products
    )

# =========================
# ANALYTICS PAGE
# =========================

elif menu == "Analytics":

    st.title("Machine Learning Analytics")

    # =========================
    # FEATURE ENGINEERING
    # =========================

    features_df = prepare_features(df)

    st.subheader("Machine Learning Features")

    st.dataframe(features_df)

    st.divider()

    # =========================
    # INTERACTIVE PRODUCT CHECK
    # =========================

    st.subheader("Check Product Category")

    selected_product = st.selectbox(
        "Choose Product",
        features_df["Product Name"]
    )

    product_data = features_df[
        features_df["Product Name"] == selected_product
    ]

    total_sold = int(
        product_data["Total Sold"].values[0]
    )

    average_sales = round(
        float(product_data["Average Daily Sales"].values[0]),
        2
    )

    st.write(
        f"Total Sold: {total_sold}"
    )

    st.write(
        f"Average Daily Sales: {average_sales}"
    )

    # SIMPLE CLUSTERING RESULT

    if total_sold >= 140:

        st.success(
            "FAST MOVING PRODUCT"
        )

    else:

        st.error(
            "SLOW MOVING PRODUCT"
        )