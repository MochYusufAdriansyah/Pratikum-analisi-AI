# ============================================================
#  analisis_tugas2.py
#  Tugas 2 - Segmentasi Pelanggan (RFM Analysis)
# ============================================================

import pandas as pd
import datetime as dt


class RFMAnalysis:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.rfm = None
        self.snapshot_date = None

    @staticmethod
    def _segmentasi(score: int) -> str:
        if score >= 13:   return 'Champions'
        elif score >= 10: return 'Loyal'
        elif score >= 7:  return 'Potential'
        else:             return 'At Risk'

    def analyze(self) -> pd.DataFrame:
        print("\n" + "=" * 55)
        print("TUGAS 2 - SEGMENTASI PELANGGAN (RFM ANALYSIS)")
        print("=" * 55)

        self.snapshot_date = self.df['Order_Date'].max() + dt.timedelta(days=1)
        print(f"Snapshot date: {self.snapshot_date.date()}")

        self.rfm = self.df.groupby('CustomerID').agg(
            Recency   = ('Order_Date',  lambda x: (self.snapshot_date - x.max()).days),
            Frequency = ('Order_ID',    'count'),
            Monetary  = ('Total_Sales', 'sum')
        ).reset_index()

        # Scoring 1-5
        self.rfm['R_Score'] = pd.qcut(
            self.rfm['Recency'], 5, labels=[5, 4, 3, 2, 1], duplicates='drop')
        self.rfm['F_Score'] = pd.qcut(
            self.rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5], duplicates='drop')
        self.rfm['M_Score'] = pd.qcut(
            self.rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5], duplicates='drop')

        self.rfm['RFM_Score'] = (
            self.rfm[['R_Score', 'F_Score', 'M_Score']].astype(int).sum(axis=1)
        )
        self.rfm['Segment'] = self.rfm['RFM_Score'].apply(self._segmentasi)

        print(f"\nHasil RFM (5 baris pertama):\n{self.rfm.head().to_string(index=False)}")
        print(f"\nDistribusi Segmen:\n{self.rfm['Segment'].value_counts()}")

        loyalists = self.rfm[self.rfm['Segment'].isin(['Champions', 'Loyal'])]
        print(f"\nPelanggan layak voucher loyalitas ({len(loyalists)} orang):")
        print(loyalists[['CustomerID', 'Recency', 'Frequency',
                          'Monetary', 'RFM_Score', 'Segment']].to_string(index=False))

        return self.rfm

    def get_rfm(self) -> pd.DataFrame:
        if self.rfm is None:
            raise ValueError("Jalankan analyze() terlebih dahulu.")
        return self.rfm

    def get_loyalists(self) -> pd.DataFrame:
        return self.rfm[self.rfm['Segment'].isin(['Champions', 'Loyal'])]
