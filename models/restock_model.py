#pakai Threshold-Based Decision Algorithm
#konsepnya Current Stock≤Minimum Stock = needed restock
import pandas as pd

def get_restock_products(inventory_df):

    # filter produk yang perlu restock
    restock_products = inventory_df[
        inventory_df["Current Stock"]
        <= inventory_df["Minimum Stock"]
    ]

    return restock_products