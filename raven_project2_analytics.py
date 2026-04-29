"""
raven_project1_analytics.py
Logistics Analytics Portfolio -- Trade Compliance & Documentation
Employer: Raven Logistics Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 1387
BASE_C = 96.4
BASE_E = 4.9
LGREY = "#F5F5F5"; NAVY = "#1B3A5C"; TEAL = "#00897B"; RED = "#C62828"; SLATE = "#546E7A"

rng = np.random.default_rng(SEED)
months = np.arange(1, 25)
comp = BASE_C + rng.normal(0, 0.5, 24)
comp = np.clip(comp, BASE_C - 1.8, BASE_C + 1.2)
err = BASE_E + rng.normal(0, 0.6, 24)
err = np.clip(err, BASE_E - 1.8, BASE_E + 2.0)

fig, ax1 = plt.subplots(figsize=(11.5, 4), facecolor=LGREY)
ax1.set_facecolor(LGREY)
ax1.plot(months, comp, color=TEAL, lw=2.2, marker="o", ms=4, label="Compliance Rate (%)")
ax2 = ax1.twinx()
ax2.bar(months, err, color=RED, alpha=0.5, label="Exception Rate (%)")
ax1.set_xlabel("Month"); ax1.set_ylabel("Compliance Rate (%)", color=TEAL)
ax2.set_ylabel("Exception Rate (%)", color=RED)
ax1.set_ylim(BASE_C - 3, BASE_C + 3); ax2.set_ylim(0, BASE_E + 5)
ax1.set_xticks(months); ax1.tick_params(axis="x", labelsize=7)
fig.legend(loc="upper left", bbox_to_anchor=(0.07, 0.93), fontsize=8, framealpha=0.85)
ax1.set_title("Trade Compliance & Documentation Exception Rate -- 24 Months",
    color=NAVY, fontsize=12, fontweight="bold")
fig.savefig("raven_project1_chart.png", dpi=150, bbox_inches="tight", facecolor=LGREY)
plt.close(fig)
print(f"Peak compliance: {np.max(comp):.2f}% (Month {np.argmax(comp)+1})")
print(f"Min exception rate: {np.min(err):.2f}% (Month {np.argmin(err)+1})")
print("Chart saved: raven_project1_chart.png")
