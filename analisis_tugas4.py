# ============================================================
#  analisis_tugas4.py
#  Tugas 4 - Uji Hipotesis Sederhana (Iklan Tinggi vs Rendah)
# ============================================================

import pandas as pd


class UjiHipotesis:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.median_ad  = None
        self.high_ads   = None
        self.low_ads    = None
        self.selisih_pct = None

    def analyze(self) -> dict:
        print("\n" + "=" * 55)
        print("TUGAS 4 - UJI HIPOTESIS: IKLAN TINGGI vs RENDAH")
        print("=" * 55)

        self.median_ad = self.df['Ad_Budget'].median()
        self.high_ads  = self.df[self.df['Ad_Budget'] >= self.median_ad]['Total_Sales']
        self.low_ads   = self.df[self.df['Ad_Budget'] <  self.median_ad]['Total_Sales']
        self.selisih_pct = (
            abs(self.high_ads.mean() - self.low_ads.mean()) / self.low_ads.mean() * 100
        )

        print(f"Median Ad Budget                 : Rp {self.median_ad:,.0f}")
        print(f"Rata-rata penjualan IKLAN TINGGI : Rp {self.high_ads.mean():,.0f}")
        print(f"Rata-rata penjualan IKLAN RENDAH : Rp {self.low_ads.mean():,.0f}")
        print(f"Selisih persentase               : {self.selisih_pct:.2f}%")

        if self.selisih_pct < 5:
            print("\nKesimpulan: Hipotesis DITOLAK - iklan tinggi tidak signifikan")
            print("meningkatkan penjualan. Pengeluaran iklan mendekati titik jenuh.")
        else:
            print("\nKesimpulan: Hipotesis DITERIMA - iklan tinggi meningkatkan penjualan.")

        return {
            'median_ad'   : self.median_ad,
            'mean_high'   : self.high_ads.mean(),
            'mean_low'    : self.low_ads.mean(),
            'std_high'    : self.high_ads.std(),
            'std_low'     : self.low_ads.std(),
            'selisih_pct' : self.selisih_pct,
        }

    def get_groups(self) -> tuple:
        return self.low_ads, self.high_ads
