"""
raven_project1_analytics.py
Logistics Analytics Portfolio -- HS Classification & Duty Analysis
Employer: Raven Logistics Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 1386
CHAPTERS = ['Ch.84', 'Ch.85', 'Ch.87', 'Ch.39', 'Ch.73', 'Ch.90', 'Ch.94', 'Ch.29']
VOLUMES = [2180, 1950, 1600, 920, 660, 410, 280, 120]
MFN_RATES = [5.5, 6.5, 6.5, 6.5, 6.5, 6.5, 6.5, 0.0]
LGREY = "#F5F5F5"; NAVY = "#1B3A5C"; TEAL = "#00897B"; AMBER = "#FF8F00"
RED = "#C62828"; SLATE = "#546E7A"

rng = np.random.default_rng(SEED)
n = len(CHAPTERS)
vols = np.array(VOLUMES, dtype=float) + rng.normal(0, 30, n)
vols = np.clip(vols, 50, 3000).astype(int)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4), facecolor=LGREY)
colors_list = [NAVY, TEAL, AMBER, RED, SLATE, "#4CAF50", "#9C27B0", "#FF5722"][:n]
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.barh(CHAPTERS[::-1], vols[::-1], color=colors_list[::-1], alpha=0.82)
ax1.set_xlabel("Shipment Volume")
ax1.set_title("HS Chapter Volume Distribution", color=NAVY, fontsize=10, fontweight="bold")
ax2.bar(CHAPTERS, MFN_RATES, color=[TEAL if r > 0 else SLATE for r in MFN_RATES], alpha=0.82)
ax2.set_ylabel("MFN Duty Rate (%)"); ax2.set_ylim(0, 9)
ax2.set_title("MFN Duty Rates by HS Chapter", color=NAVY, fontsize=10, fontweight="bold")
ax2.tick_params(axis="x", labelsize=7)
fig.suptitle(f"HS Classification & Duty Analysis -- Total: {int(np.sum(vols)):,} Shipments",
    color=NAVY, fontsize=12, fontweight="bold")
plt.tight_layout()
fig.savefig("raven_project1_chart.png", dpi=150, bbox_inches="tight", facecolor=LGREY)
plt.close(fig)
print(f"Top chapter: {CHAPTERS[0]} ({vols[0]:,} shipments)")
print(f"Total shipments: {int(np.sum(vols)):,}")
print("Chart saved: raven_project1_chart.png")
