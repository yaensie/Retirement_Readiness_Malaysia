from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Retirement Readiness Malaysia (SDG 8)",
    layout="wide",
)

st.title("An Actuarial Assessment of Retirement Readiness & Savings Adequacy Across Malaysian States and Income Groups")
st.caption("SDG 8: Decent Work and Economic Growth | Base Model: Age 25–60, 60% Assumed Replacement Rate, Real Annuity PV")

base_df = pd.read_csv("data/processed/retirement_readiness_base_case.csv")
sens_df = pd.read_csv("data/processed/sensitivity_summary.csv")
charts_dir = Path("outputs/charts")

# Kawalan interaktif di sidebar
st.sidebar.header("Interactive Scenario Simulator (Median Wage)")
selected_state = st.sidebar.selectbox(
    "Select State / Federal Territory",
    sorted(base_df["state"].unique()),
    index=sorted(base_df["state"].unique()).index("Selangor") if "Selangor" in base_df["state"].values else 0,
)
div_pct = st.sidebar.slider("EPF Nominal Dividend Assumption (%)", min_value=3.50, max_value=7.50, value=5.87, step=0.05)
extra_infl_pct = st.sidebar.slider("Additional Inflation Shock (% pts)", min_value=-1.00, max_value=3.00, value=0.00, step=0.10)
retire_age = st.sidebar.slider("Retirement Age", min_value=55, max_value=65, value=60, step=1)
repl_pct = st.sidebar.slider("Assumed Income Replacement Rate (%)", min_value=40, max_value=80, value=60, step=5)

state_row = base_df[(base_df["state"] == selected_state) & (base_df["income_group"] == "Median Wage")].iloc[0]

w0 = float(state_row["starting_monthly_wage_rm"])
ex_60 = float(state_row["ex_60_64"])
pi = (float(state_row["inflation_yoy_pct"]) + extra_infl_pct) / 100.0
g = pi
i = div_pct / 100.0
r = (1.0 + i) / (1.0 + pi) - 1.0
n_years = retire_age - 25
t_retire = max(5.0, ex_60 + (60 - retire_age))
contrib_rate = 0.24 if w0 <= 5000 else 0.23

annual_c1 = w0 * 12.0 * contrib_rate
if np.isclose(i, g):
    fv_savings = annual_c1 * n_years * ((1.0 + i) ** (n_years - 1))
else:
    fv_savings = annual_c1 * (((1.0 + i) ** n_years - (1.0 + g) ** n_years) / (i - g))

final_annual_wage = (w0 * 12.0) * ((1.0 + g) ** (n_years - 1))
target_annual_income = (repl_pct / 100.0) * final_annual_wage
annuity_factor = (1.0 - (1.0 + r) ** (-t_retire)) / r
required_savings = target_annual_income * annuity_factor
readiness_ratio = (fv_savings / required_savings) * 100.0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Projected Savings (RM)", f"{fv_savings:,.0f}")
c2.metric("Required Savings (RM)", f"{required_savings:,.0f}")
c3.metric("Readiness Ratio (%)", f"{readiness_ratio:.2f}%")
c4.metric("Real Return Rate r (%)", f"{r * 100:.2f}%")

st.subheader("Base-Case Results Across All States")
st.dataframe(base_df, width='stretch')

st.subheader("Sensitivity Summary (Focus States)")
st.dataframe(sens_df, width='stretch')

st.subheader("Visualizations")
for img_name in [
    "chart1_state_readiness.png",
    "chart2_sensitivity_scenarios.png",
    "chart3_retirement_age_impact.png",
]:
    img_path = charts_dir / img_name
    if img_path.exists():
        st.image(str(img_path), width='stretch')
