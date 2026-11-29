import numpy as np
import pandas as pd

wages = pd.read_csv("data/processed/clean_wages_state_both.csv")
lt = pd.read_csv("data/processed/clean_lifetables_state_both.csv")
cpi = pd.read_csv("data/processed/clean_cpi_state_annual.csv")

w_2025 = wages[(wages["year"] == 2025) & (wages["state"] != "Malaysia")][["state", "wages_median"]]
lt_60 = (
    lt[lt["age"] == "60-64"]
    .sort_values("year")
    .groupby("state", as_index=False)
    .last()[["state", "life_expectancy"]]
    .rename(columns={"life_expectancy": "ex_60_64"})
)
infl = cpi[cpi["year"] >= 2020].groupby("state", as_index=False)["inflation_yoy_pct"].mean()

base = w_2025.merge(lt_60, on="state").merge(infl, on="state")

ENTRY_AGE = 25
REPLACEMENT_RATE = 0.60

def run_scenario(row, div_rate: float, extra_infl_pct: float, retire_age: int):
    w0 = float(row["wages_median"])
    pi = (float(row["inflation_yoy_pct"]) + extra_infl_pct) / 100.0
    g = pi
    i = div_rate
    r = (1.0 + i) / (1.0 + pi) - 1.0

    n_years = retire_age - ENTRY_AGE
    # Anggaran pelarasan baki jangka hayat persaraan mengikut umur bersara (55, 60, 65)
    t_retire = max(5.0, float(row["ex_60_64"]) + (60 - retire_age))
    contrib_rate = 0.24 if w0 <= 5000 else 0.23

    annual_c1 = w0 * 12.0 * contrib_rate
    if np.isclose(i, g):
        fv_savings = annual_c1 * n_years * ((1.0 + i) ** (n_years - 1))
    else:
        fv_savings = annual_c1 * (((1.0 + i) ** n_years - (1.0 + g) ** n_years) / (i - g))

    final_annual_wage = (w0 * 12.0) * ((1.0 + g) ** (n_years - 1))
    target_annual_income = REPLACEMENT_RATE * final_annual_wage
    annuity_factor = (1.0 - (1.0 + r) ** (-t_retire)) / r
    required_savings = target_annual_income * annuity_factor

    return round((fv_savings / required_savings) * 100.0, 2)

focus_states = ["Selangor", "W.P. Kuala Lumpur", "W.P. Putrajaya", "Johor", "Kelantan"]
sub = base[base["state"].isin(focus_states)].copy()

scenarios = [
    ("Base (Div 5.87%, Ret 60)", 0.0587, 0.0, 60),
    ("Shariah Div (5.54%, Ret 60)", 0.0554, 0.0, 60),
    ("Stress (Div 4.50%, +1.5% Infl, Ret 60)", 0.0450, 1.5, 60),
    ("Retire Age 55 (Div 5.87%)", 0.0587, 0.0, 55),
    ("Retire Age 65 (Div 5.87%)", 0.0587, 0.0, 65),
]

for label, div_r, add_pi, ret_a in scenarios:
    sub[label] = sub.apply(lambda r: run_scenario(r, div_r, add_pi, ret_a), axis=1)

sub.to_csv("data/processed/sensitivity_summary.csv", index=False)
print(sub.drop(columns=["wages_median", "ex_60_64", "inflation_yoy_pct"]).to_string(index=False))
