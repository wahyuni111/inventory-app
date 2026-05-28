import pandas as pd

def get_average_daily_sales(df):

    # ubah kolom date menjadi datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # hitung total penjualan per hari per produk
    daily_sales = df.groupby(
        ["Date", "Product Name"]
    )["Quantity"].sum().reset_index()

    # hitung rata-rata penjualan harian
    average_sales = daily_sales.groupby(
        "Product Name"
    )["Quantity"].mean()

    # urutkan dari terbesar
    average_sales = average_sales.sort_values(ascending=False)

    return average_sales

#untuk rata rata penjualan produk,kita menggunakan algoritma agregation analysis yaitu grouping and averaging and sorting
#agar bisa prediksi stok, estimasi restock, analisis demand