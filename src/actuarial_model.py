import numpy as np
import pandas as pd

# Muat data bersih
wages = pd.read_csv("data/processed/clean_wages_state_both.csv")
lt = pd.read_csv("data/processed/clean_lifetables_state_both.csv")
cpi = pd.read_csv("data/processed/clean_cpi_state_annual.csv")

# Sediakan jadual asas negeri
w_2025 = wages[(wages["year"] == 2025) & (wages["state"] != "Malaysia")][["state", "wages_median", "wages_mean"]]
lt_60 = (
    lt[lt["age"] == "60-64"]
    .sort_values("year")
    .groupby("state", as_index=False)
    .last()[["state", "life_expectancy"]]
    .rename(columns={"life_expectancy": "ex_60_64"})
)
infl = (
    cpi[cpi["year"] >= 2020]
    .groupby("state", as_index=False)["inflation_yoy_pct"]
    .mean()
)

df = w_2025.merge(lt_60, on="state").merge(infl, on="state")

# Parameter asas aktuari
ENTRY_AGE = 25
RETIRE_AGE = 60
N_YEARS = RETIRE_AGE - ENTRY_AGE  # 35 tahun
NOMINAL_DIV = 0.0587               # 5.87% purata dividen konvensional 2017-2024
REPLACEMENT_RATE = 0.60            # 60% andaian kadar penggantian pendapatan

def epf_total_rate(monthly_wage: float) -> float:
    # 11% pekerja + 13% majikan (<= RM5,000) atau 12% majikan (> RM5,000)
    return 0.24 if monthly_wage <= 5000 else 0.23

def calculate_readiness(row, wage_col: str):
    w0 = float(row[wage_col])
    pi = float(row["inflation_yoy_pct"]) / 100.0
    g = pi  # Pertumbuhan gaji nominal = inflasi (gaji benar kekal)
    i = NOMINAL_DIV
    r = (1.0 + i) / (1.0 + pi) - 1.0  # Kadar faedah benar (real interest rate)
    t_retire = float(row["ex_60_64"])
    contrib_rate = epf_total_rate(w0)

    # 1. Unjuran Simpanan Persaraan (Future Value of increasing annual contributions)
    annual_c1 = w0 * 12.0 * contrib_rate
    if np.isclose(i, g):
        fv_savings = annual_c1 * N_YEARS * ((1.0 + i) ** (N_YEARS - 1))
    else:
        fv_savings = annual_c1 * (((1.0 + i) ** N_YEARS - (1.0 + g) ** N_YEARS) / (i - g))

    # 2. Gaji Tahunan Terakhir Sebelum Bersara (umur 59 -> 60)
    final_annual_wage = (w0 * 12.0) * ((1.0 + g) ** (N_YEARS - 1))
    target_annual_income = REPLACEMENT_RATE * final_annual_wage

    # 3. Simpanan Diperlukan (PV anuiti benar sepanjang tempoh ex_60_64)
    annuity_factor = (1.0 - (1.0 + r) ** (-t_retire)) / r
    required_savings = target_annual_income * annuity_factor

    # 4. Nisbah Kesediaan Persaraan (%) & Jurang Simpanan (RM)
    readiness_ratio = (fv_savings / required_savings) * 100.0
    savings_gap = required_savings - fv_savings

    return pd.Series({
        "contrib_rate_pct": round(contrib_rate * 100, 1),
        "real_rate_pct": round(r * 100, 2),
        "projected_savings_rm": round(fv_savings, 2),
        "required_savings_rm": round(required_savings, 2),
        "savings_gap_rm": round(savings_gap, 2),
        "readiness_ratio_pct": round(readiness_ratio, 2),
    })

results = []
for group_label, col in [("Median Wage", "wages_median"), ("Mean Wage", "wages_mean")]:
    temp = df[["state", col, "ex_60_64", "inflation_yoy_pct"]].copy()
    temp = temp.rename(columns={col: "starting_monthly_wage_rm"})
    temp["income_group"] = group_label
    metrics = temp.apply(lambda row: calculate_readiness(row, "starting_monthly_wage_rm"), axis=1)
    results.append(pd.concat([temp, metrics], axis=1))

final_df = pd.concat(results, ignore_index=True)
final_df.to_csv("data/processed/retirement_readiness_base_case.csv", index=False)

print("=== KEPUTUSAN KES ASAS: MEDIAN WAGE (DISUSUN MENGIKUT READINESS RATIO TERENDAH) ===")
med_view = final_df[final_df["income_group"] == "Median Wage"].sort_values("readiness_ratio_pct")
print(med_view[["state", "starting_monthly_wage_rm", "ex_60_64", "inflation_yoy_pct", "projected_savings_rm", "required_savings_rm", "readiness_ratio_pct"]].to_string(index=False))

print("\n=== KEPUTUSAN KES ASAS: MEAN WAGE (DISUSUN MENGIKUT READINESS RATIO TERENDAH) ===")
mean_view = final_df[final_df["income_group"] == "Mean Wage"].sort_values("readiness_ratio_pct")
print(mean_view[["state", "starting_monthly_wage_rm", "ex_60_64", "inflation_yoy_pct", "projected_savings_rm", "required_savings_rm", "readiness_ratio_pct"]].to_string(index=False))
