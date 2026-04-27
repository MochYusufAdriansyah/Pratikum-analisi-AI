# ============================================================
#  visualisasi.py
#  Kelas untuk membuat semua chart visualisasi (5 chart)
# ============================================================

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import pandas as pd


class Visualisasi:
    COLORS     = ['#7B61FF', '#00C9A7', '#FFB347', '#FF6B6B', '#4FC3F7']
    BG         = '#1a1d2e'
    FIG_BG     = '#0f1117'
    TEXT       = '#e0e0e0'
    GRID       = '#2e3150'
    SEG_COLORS = {
        'Champions': '#00C9A7',
        'Loyal':     '#7B61FF',
        'Potential': '#FFB347',
        'At Risk':   '#FF6B6B',
    }

    def __init__(self, df: pd.DataFrame, rfm: pd.DataFrame,
                 cat_stats: pd.DataFrame, low_ads, high_ads,
                 avg_price: float):
        self.df        = df
        self.rfm       = rfm
        self.cat_stats = cat_stats
        self.low_ads   = low_ads
        self.high_ads  = high_ads
        self.avg_price = avg_price

    # ── helper ──────────────────────────────────────────────
    def _style_ax(self, ax, title: str):
        ax.set_facecolor(self.BG)
        ax.set_title(title, color=self.TEXT, fontsize=12, fontweight='bold', pad=10)
        ax.tick_params(colors=self.TEXT, labelsize=9)
        for sp in ax.spines.values():
            sp.set_edgecolor(self.GRID)
        ax.xaxis.label.set_color(self.TEXT)
        ax.yaxis.label.set_color(self.TEXT)
        ax.grid(color=self.GRID, linestyle='--', linewidth=0.5, alpha=0.7)

    # ── chart 1 ─────────────────────────────────────────────
    def _chart_underperformer(self, ax):
        self._style_ax(ax, 'Tugas 1 - Scatter Plot: Identifikasi Produk Underperformer\n(Harga Tinggi x Volume Rendah)')

        cats_unique = self.df['Product_Category'].unique()
        cat_color   = {c: self.COLORS[i] for i, c in enumerate(cats_unique)}

        for cat_name in cats_unique:
            sub = self.df[self.df['Product_Category'] == cat_name]
            ax.scatter(sub['Price_Per_Unit'] / 1e6, sub['Quantity'],
                       color=cat_color[cat_name], alpha=0.7, s=60,
                       label=cat_name, edgecolors='white', linewidths=0.4)

        under = self.df[self.df['is_underperformer']]
        ax.scatter(under['Price_Per_Unit'] / 1e6, under['Quantity'],
                   s=160, facecolors='none', edgecolors='#FF6B6B',
                   linewidths=2.5, zorder=5,
                   label=f'Underperformer ({len(under)})')
        ax.axvline(self.avg_price / 1e6, color='#FFB347', linestyle='--',
                   linewidth=1.5, label=f'Rata-rata Harga (Rp {self.avg_price/1e6:.2f}M)')
        ax.set_xlabel('Price Per Unit (Juta Rp)', fontsize=10)
        ax.set_ylabel('Quantity Terjual', fontsize=10)
        leg = ax.legend(fontsize=8, framealpha=0.2, labelcolor=self.TEXT)
        leg.get_frame().set_facecolor(self.BG)

    # ── chart 2 ─────────────────────────────────────────────
    def _chart_rfm_pie(self, ax):
        self._style_ax(ax, 'Tugas 2 - Pie Chart: Distribusi Segmen RFM')

        seg_counts = self.rfm['Segment'].value_counts()
        c_list     = [self.SEG_COLORS.get(s, '#aaa') for s in seg_counts.index]
        _, _, autotexts = ax.pie(
            seg_counts, labels=seg_counts.index, autopct='%1.1f%%',
            colors=c_list, startangle=140,
            textprops={'color': self.TEXT, 'fontsize': 9},
            wedgeprops={'edgecolor': self.FIG_BG, 'linewidth': 2})
        for a in autotexts:
            a.set_color(self.FIG_BG)
            a.set_fontweight('bold')

    # ── chart 3 ─────────────────────────────────────────────
    def _chart_rfm_scatter(self, ax):
        self._style_ax(ax, 'Tugas 2 - Scatter: Frequency vs Monetary per Segmen')

        for seg, color in self.SEG_COLORS.items():
            s = self.rfm[self.rfm['Segment'] == seg]
            ax.scatter(s['Frequency'], s['Monetary'] / 1e6,
                       color=color, alpha=0.75, s=70, label=seg,
                       edgecolors='white', linewidths=0.3)
        ax.set_xlabel('Frequency (jumlah order)', fontsize=10)
        ax.set_ylabel('Monetary (Juta Rp)', fontsize=10)
        leg = ax.legend(fontsize=8, framealpha=0.2, labelcolor=self.TEXT)
        leg.get_frame().set_facecolor(self.BG)

    # ── chart 4 ─────────────────────────────────────────────
    def _chart_efisiensi(self, ax):
        self._style_ax(ax, 'Tugas 3 - Bar Chart: Efisiensi Anggaran per Kategori\n(Revenue / Ad Spend)')

        bar_colors = [self.COLORS[i % len(self.COLORS)]
                      for i in range(len(self.cat_stats))]
        bars = ax.barh(self.cat_stats['Product_Category'],
                       self.cat_stats['Efficiency'],
                       color=bar_colors, edgecolor=self.FIG_BG)
        for bar, val in zip(bars, self.cat_stats['Efficiency']):
            ax.text(bar.get_width() + 0.01,
                    bar.get_y() + bar.get_height() / 2,
                    f'{val:.2f}x', va='center', ha='left',
                    color=self.TEXT, fontsize=9, fontweight='bold')
        ax.set_xlabel('Rasio Efisiensi (Revenue / Ad Budget)', fontsize=9)
        ax.set_xlim(0, self.cat_stats['Efficiency'].max() * 1.25)

    # ── chart 5 ─────────────────────────────────────────────
    def _chart_hipotesis(self, ax):
        self._style_ax(ax, 'Tugas 4 - Bar Chart: Uji Hipotesis\nIklan Tinggi vs Iklan Rendah')

        labels    = ['Iklan Rendah\n(< Median)', 'Iklan Tinggi\n(>= Median)']
        means     = [self.low_ads.mean(),  self.high_ads.mean()]
        stds      = [self.low_ads.std(),   self.high_ads.std()]
        b_colors  = ['#FF6B6B', '#00C9A7']

        bars = ax.bar(labels, [m / 1e6 for m in means],
                      color=b_colors,
                      yerr=[s / 1e6 for s in stds], capsize=8,
                      error_kw={'ecolor': self.TEXT, 'elinewidth': 1.5},
                      edgecolor=self.FIG_BG)
        for bar, val in zip(bars, means):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + stds[0] / 1e6 + 0.05,
                    f'Rp {val/1e6:.2f}M',
                    ha='center', va='bottom',
                    color=self.TEXT, fontsize=10, fontweight='bold')
        ax.set_ylabel('Rata-rata Total Sales (Juta Rp)', fontsize=9)

    # ── main render ─────────────────────────────────────────
    def render(self, output_file: str = 'hasil_visualisasi.png'):
        print("\n" + "=" * 55)
        print("MEMBUAT VISUALISASI...")
        print("=" * 55)

        fig = plt.figure(figsize=(18, 22))
        fig.patch.set_facecolor(self.FIG_BG)
        gs  = gridspec.GridSpec(3, 2, figure=fig, hspace=0.45, wspace=0.35)

        self._chart_underperformer(fig.add_subplot(gs[0, :]))
        self._chart_rfm_pie       (fig.add_subplot(gs[1, 0]))
        self._chart_rfm_scatter   (fig.add_subplot(gs[1, 1]))
        self._chart_efisiensi     (fig.add_subplot(gs[2, 0]))
        self._chart_hipotesis     (fig.add_subplot(gs[2, 1]))

        fig.suptitle(
            'Analisis Performa Penjualan E-commerce\n'
            'Laporan Praktikum - Analisis & Visualisasi Data',
            color=self.TEXT, fontsize=16, fontweight='bold', y=0.98)

        plt.savefig(output_file, dpi=150, bbox_inches='tight',
                    facecolor=fig.get_facecolor())
        plt.show()
        print(f"\nVisualisasi disimpan sebagai '{output_file}'")
