import pandas as pd


def prepare_features(df):

    # =========================
    # PASTIKAN DATE FORMAT
    # =========================

    df["Date"] = pd.to_datetime(df["Date"])


    # =========================
    # TOTAL SOLD PER PRODUCT
    # =========================

    total_sold = (
        df.groupby("Product Name")["Quantity"]
        .sum()
        .reset_index()
    )

    total_sold.columns = [
        "Product Name",
        "Total Sold"
    ]


    # =========================
    # DAILY SALES
    # =========================

    daily_sales = (
        df.groupby(
            ["Date", "Product Name"]
        )["Quantity"]
        .sum()
        .reset_index()
    )


    # =========================
    # AVERAGE DAILY SALES
    # =========================

    average_sales = (
        daily_sales.groupby("Product Name")["Quantity"]
        .mean()
        .reset_index()
    )

    average_sales.columns = [
        "Product Name",
        "Average Daily Sales"
    ]


    # =========================
    # COMBINE FEATURES
    # =========================

    features_df = pd.merge(
        total_sold,
        average_sales,
        on="Product Name"
    )


    # =========================
    # ROUND NUMBER
    # =========================

    features_df["Average Daily Sales"] = (
        features_df["Average Daily Sales"]
        .round(2)
    )


    return features_df