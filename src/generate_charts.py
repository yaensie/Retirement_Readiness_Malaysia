from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

out_dir = Path("outputs/charts")
out_dir.mkdir(parents=True, exist_ok=True)

base_df = pd.read_csv("data/processed/retirement_readiness_base_case.csv")
sens_df = pd.read_csv("data/processed/sensitivity_summary.csv")

plt.style.use("seaborn-v0_8-whitegrid")

# --- CARTA 1: Readiness Ratio Mengikut Negeri (Median vs Mean Wage) ---
piv = base_df.pivot(index="state", columns="income_group", values="readiness_ratio_pct").sort_values("Median Wage")
y = np.arange(len(piv))
height = 0.38

fig, ax = plt.subplots(figsize=(11, 7))
ax.barh(y - height / 2, piv["Median Wage"], height, label="Median Wage", color="#1f77b4")
ax.barh(y + height / 2, piv["Mean Wage"], height, label="Mean Wage", color="#ff7f0e")
ax.axvline(100, color="red", linestyle="--", linewidth=1.3, label="100% Adequacy Threshold")
ax.set_yticks(y)
ax.set_yticklabels(piv.index)
ax.set_xlabel("Retirement Readiness Ratio (%)")
ax.set_title("Base-Case Retirement Readiness Ratio Across Malaysian States (Age 60, 60% Replacement)")
ax.legend(loc="lower right")
plt.tight_layout()
plt.savefig(out_dir / "chart1_state_readiness.png", dpi=300)
plt.close()

# --- CARTA 2: Sensitiviti Dividen & Inflasi ---
states = sens_df["state"]
x = np.arange(len(states))
w = 0.25

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.bar(x - w, sens_df["Base (Div 5.87%, Ret 60)"], w, label="Base (Div 5.87%)", color="#2ca02c")
ax.bar(x, sens_df["Shariah Div (5.54%, Ret 60)"], w, label="Shariah Mean (Div 5.54%)", color="#17becf")
ax.bar(x + w, sens_df["Stress (Div 4.50%, +1.5% Infl, Ret 60)"], w, label="Stress (Div 4.50%, +1.5% Infl)", color="#d62728")
ax.axhline(100, color="black", linestyle="--", linewidth=1.2, label="100% Adequacy Threshold")
ax.set_xticks(x)
ax.set_xticklabels(states)
ax.set_ylabel("Retirement Readiness Ratio (%)")
ax.set_title("Sensitivity of Retirement Readiness to EPF Dividend & State Inflation")
ax.legend()
plt.tight_layout()
plt.savefig(out_dir / "chart2_sensitivity_scenarios.png", dpi=300)
plt.close()

# --- CARTA 3: Kesan Umur Persaraan (55 vs 60 vs 65) ---
fig, ax = plt.subplots(figsize=(10, 5.5))
ax.bar(x - w, sens_df["Retire Age 55 (Div 5.87%)"], w, label="Retire Age 55", color="#9467bd")
ax.bar(x, sens_df["Base (Div 5.87%, Ret 60)"], w, label="Retire Age 60 (Base)", color="#1f77b4")
ax.bar(x + w, sens_df["Retire Age 65 (Div 5.87%)"], w, label="Retire Age 65", color="#8c564b")
ax.axhline(100, color="black", linestyle="--", linewidth=1.2, label="100% Adequacy Threshold")
ax.set_xticks(x)
ax.set_xticklabels(states)
ax.set_ylabel("Retirement Readiness Ratio (%)")
ax.set_title("Impact of Retirement Age on Retirement Readiness Ratio (Median Wage)")
ax.legend()
plt.tight_layout()
plt.savefig(out_dir / "chart3_retirement_age_impact.png", dpi=300)
plt.close()

print("Berjaya jana 3 carta dalam outputs/charts/:")
for f in sorted(out_dir.glob("*.png")):
    print("-", f.name)
