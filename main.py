# ============================================================
#  main.py
#  Entry point - jalankan file ini untuk memulai analisis
#  Cara pakai: py main.py
# ============================================================

import warnings
warnings.filterwarnings('ignore')

from data_loader    import DataLoader
from analisis_tugas1 import UnderperformerAnalysis
from analisis_tugas2 import RFMAnalysis
from analisis_tugas3 import EfisiensiKategori
from analisis_tugas4 import UjiHipotesis
from visualisasi    import Visualisasi


def main():
    print("\n" + "=" * 55)
    print("  PRAKTIKUM ANALISIS & VISUALISASI DATA")
    print("  Analisis Performa Penjualan E-commerce")
    print("=" * 55)

    # ── 1. Load & Clean Data ─────────────────────────────────
    loader = DataLoader('data_penjualan.csv')
    loader.load()
    loader.clean()
    df = loader.get_data()

    # ── 2. Tugas 1: Underperformer ───────────────────────────
    t1   = UnderperformerAnalysis(df)
    df   = t1.analyze()           # df kini punya kolom is_underperformer
    avg_price = t1.get_avg_price()

    # ── 3. Tugas 2: RFM Analysis ─────────────────────────────
    t2  = RFMAnalysis(df)
    rfm = t2.analyze()

    # ── 4. Tugas 3: Efisiensi Kategori ───────────────────────
    t3        = EfisiensiKategori(df)
    cat_stats = t3.analyze()

    # ── 5. Tugas 4: Uji Hipotesis ────────────────────────────
    t4 = UjiHipotesis(df)
    t4.analyze()
    low_ads, high_ads = t4.get_groups()

    # ── 6. Visualisasi ───────────────────────────────────────
    viz = Visualisasi(
        df        = df,
        rfm       = rfm,
        cat_stats = cat_stats,
        low_ads   = low_ads,
        high_ads  = high_ads,
        avg_price = avg_price,
    )
    viz.render('hasil_visualisasi.png')

    print("\n" + "=" * 55)
    print("  SELESAI - Semua tugas berhasil dianalisis!")
    print("=" * 55)


if __name__ == '__main__':
    main()
