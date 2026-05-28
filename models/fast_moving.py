import pandas as pd

def get_fast_moving_products(df):

    fast_moving = (
        df.groupby("Product Name")["Quantity"]
        .sum()
        .reset_index()
        .sort_values(by="Quantity", ascending=False)
        .head(10)
    )

    return fast_moving

#algoritma yg digunain agregartion analysis yaitu grouping and summing and sorting
#sorting yang dipakai yaitu ascending false untuk mengurutkan dari yang terbesar ke yang terkecil