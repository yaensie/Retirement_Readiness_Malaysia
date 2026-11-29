from pathlib import Path
import pandas as pd

raw_dir = Path("data/raw")
proc_dir = Path("data/processed")
proc_dir.mkdir(parents=True, exist_ok=True)

# 1. CPI overall per state (monthly -> annual average & YoY inflation)
cpi = pd.read_csv(raw_dir / "cpi_2d_state.csv")
cpi_overall = cpi[cpi["division"] == "overall"].copy()
cpi_overall["year"] = pd.to_datetime(cpi_overall["date"]).dt.year
cpi_annual = (
    cpi_overall.groupby(["state", "year"], as_index=False)["index"]
    .mean()
    .rename(columns={"index": "cpi_annual_avg"})
    .sort_values(["state", "year"])
)
cpi_annual["inflation_yoy_pct"] = (
    cpi_annual.groupby("state")["cpi_annual_avg"].pct_change() * 100
)
cpi_annual.to_csv(proc_dir / "clean_cpi_state_annual.csv", index=False)

# 2. Wages by state (filter sex == 'both', keep state-level rows separate from Malaysia)
wages_state = pd.read_csv(raw_dir / "wages_state.csv")
wages_state["year"] = pd.to_datetime(wages_state["date"]).dt.year
wages_state_both = wages_state[wages_state["sex"] == "both"].copy()
wages_state_both.to_csv(proc_dir / "clean_wages_state_both.csv", index=False)

# 3. Wages by age (filter sex == 'both')
wages_age = pd.read_csv(raw_dir / "wages_age.csv")
wages_age["year"] = pd.to_datetime(wages_age["date"]).dt.year
wages_age_both = wages_age[wages_age["sex"] == "both"].copy()
wages_age_both.to_csv(proc_dir / "clean_wages_age_both.csv", index=False)

# 4. Formal wages by state
formal_wages = pd.read_csv(raw_dir / "formal_wages_state.csv")
formal_wages["year"] = pd.to_datetime(formal_wages["date"]).dt.year
formal_wages.to_csv(proc_dir / "clean_formal_wages_state.csv", index=False)

# 5. Life tables by state (filter sex == 'both')
lt = pd.read_csv(raw_dir / "lifetables_state.csv")
lt["year"] = pd.to_datetime(lt["date"]).dt.year
lt_both = lt[lt["sex"] == "both"].copy()
lt_both.to_csv(proc_dir / "clean_lifetables_state_both.csv", index=False)

# 6. HIES by state (household reference)
hies = pd.read_csv(raw_dir / "hies_state.csv")
hies["year"] = pd.to_datetime(hies["date"]).dt.year
hies.to_csv(proc_dir / "clean_hies_state.csv", index=False)

print("Selesai menjana fail dalam data/processed:")
for f in sorted(proc_dir.glob("*.csv")):
    df_out = pd.read_csv(f)
    print(f"- {f.name}: {df_out.shape}")
