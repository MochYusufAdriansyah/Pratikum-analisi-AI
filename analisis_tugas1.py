# ============================================================
#  analisis_tugas1.py
#  Tugas 1 - Identifikasi Produk Underperformer
# ============================================================

import pandas as pd


class UnderperformerAnalysis:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.avg_price = None
        self.q1_quantity = None
        self.result = None

    def analyze(self) -> pd.DataFrame:
        print("\n" + "=" * 55)
        print("TUGAS 1 - IDENTIFIKASI PRODUK UNDERPERFORMER")
        print("=" * 55)

        self.avg_price   = self.df['Price_Per_Unit'].mean()
        self.q1_quantity = self.df['Quantity'].quantile(0.25)

        self.df['is_underperformer'] = (
            (self.df['Price_Per_Unit'] > self.avg_price) &
            (self.df['Quantity'] <= self.q1_quantity)
        )

        self.result = self.df[self.df['is_underperformer']]

        print(f"Rata-rata harga        : Rp {self.avg_price:,.0f}")
        print(f"Kuartil bawah (Q1) Qty : {self.q1_quantity}")
        print(f"Jumlah underperformer  : {len(self.result)}")
        print("\nContoh underperformer:")
        print(self.result[['Order_ID', 'Product_Category',
                            'Price_Per_Unit', 'Quantity']].head(10).to_string(index=False))

        return self.df  # df sudah ada kolom is_underperformer

    def get_underperformers(self) -> pd.DataFrame:
        if self.result is None:
            raise ValueError("Jalankan analyze() terlebih dahulu.")
        return self.result

    def get_avg_price(self) -> float:
        return self.avg_price

    def get_q1_quantity(self) -> float:
        return self.q1_quantity
