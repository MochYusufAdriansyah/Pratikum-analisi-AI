# ============================================================
#  data_loader.py
#  Kelas untuk memuat dan membersihkan data
# ============================================================

import pandas as pd


class DataLoader:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None

    def load(self) -> pd.DataFrame:
        self.df = pd.read_csv(self.file_path)
        print("=" * 55)
        print("PREVIEW DATA (5 baris pertama)")
        print("=" * 55)
        print(self.df.head())
        print(f"\nShape awal : {self.df.shape}")
        print(f"\nTipe Data  :\n{self.df.dtypes}")
        return self.df

    def clean(self) -> pd.DataFrame:
        if self.df is None:
            raise ValueError("Data belum di-load. Panggil load() terlebih dahulu.")

        print("\n" + "=" * 55)
        print("DATA CLEANING")
        print("=" * 55)
        print(f"\nMissing values sebelum cleaning:\n{self.df.isnull().sum()}")

        # Hapus Total_Sales yang kosong
        self.df = self.df[self.df['Total_Sales'].notna()]

        # Hapus harga nol atau negatif
        self.df = self.df[self.df['Price_Per_Unit'] > 0]

        # Konversi kolom tanggal
        self.df['Order_Date'] = pd.to_datetime(self.df['Order_Date'])

        print(f"\nShape setelah cleaning : {self.df.shape}")
        print(f"\nStatistik Deskriptif:\n{self.df.describe()}")
        return self.df

    def get_data(self) -> pd.DataFrame:
        if self.df is None:
            raise ValueError("Data belum di-load.")
        return self.df
