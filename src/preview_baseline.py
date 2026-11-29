import pandas as pd

wages = pd.read_csv("data/processed/clean_wages_state_both.csv")
lt = pd.read_csv("data/processed/clean_lifetables_state_both.csv")
cpi = pd.read_csv("data/processed/clean_cpi_state_annual.csv")

latest_wage_year = int(wages["year"].max())
w_latest = wages[(wages["year"] == latest_wage_year) & (wages["state"] != "Malaysia")][["state", "wages_median", "wages_mean"]]

# Semak jangka hayat pada umur 60-64 (proxy jangkaan tempoh persaraan dari umur 60)
lt_60 = lt[lt["age"] == "60-64"].sort_values("year").groupby("state", as_index=False).last()[["state", "year", "life_expectancy"]]
lt_60 = lt_60.rename(columns={"year": "lt_year", "life_expectancy": "ex_60_64"})

infl = cpi[cpi["year"] >= 2020].groupby("state", as_index=False)["inflation_yoy_pct"].mean().round(2)

merged = w_latest.merge(lt_60, on="state").merge(infl, on="state")
print(f"Tahun asas upah digunakan: {latest_wage_year}")
print(merged.to_string(index=False))
