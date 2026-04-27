# ============================================================
#  analisis_tugas3.py
#  Tugas 3 - Analisis Efisiensi Kategori Produk
# ============================================================

import pandas as pd


class EfisiensiKategori:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.cat_stats = None

    def analyze(self) -> pd.DataFrame:
        print("\n" + "=" * 55)
        print("TUGAS 3 - ANALISIS EFISIENSI KATEGORI PRODUK")
        print("=" * 55)

        self.cat_stats = self.df.groupby('Product_Category').agg(
            Revenue  = ('Total_Sales', 'sum'),
            Ad_Spend = ('Ad_Budget',   'sum')
        ).reset_index()

        self.cat_stats['Efficiency'] = (
            self.cat_stats['Revenue'] / self.cat_stats['Ad_Spend']
        )

        # Urut dari paling tidak efisien ke paling efisien
        self.cat_stats = self.cat_stats.sort_values('Efficiency')

        print("\nEfisiensi per Kategori (tidak efisien -> efisien):")
        print(self.cat_stats[['Product_Category', 'Revenue',
                               'Ad_Spend', 'Efficiency']].to_string(index=False))

        best  = self.cat_stats.iloc[-1]
        worst = self.cat_stats.iloc[0]
        print(f"\nKategori PALING EFISIEN  : {best['Product_Category']} ({best['Efficiency']:.2f}x)")
        print(f"Kategori PALING BOROS    : {worst['Product_Category']} ({worst['Efficiency']:.2f}x)")

        return self.cat_stats

    def get_stats(self) -> pd.DataFrame:
        if self.cat_stats is None:
            raise ValueError("Jalankan analyze() terlebih dahulu.")
        return self.cat_stats
