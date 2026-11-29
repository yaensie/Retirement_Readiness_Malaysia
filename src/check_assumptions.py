import pandas as pd

epf_text = """year,konvensional_pct,simpanan_shariah_pct
2017,6.90,6.40
2018,6.15,5.90
2019,5.45,5.00
2020,5.20,4.90
2021,6.10,5.65
2022,5.35,4.75
2023,5.50,5.40
2024,6.30,6.30"""

from io import StringIO
epf = pd.read_csv(StringIO(epf_text))
print("Purata Dividen KWSP (2017-2024):")
print(epf[["konvensional_pct", "simpanan_shariah_pct"]].mean().round(2))

cpi = pd.read_csv("data/processed/clean_cpi_state_annual.csv")
recent_cpi = cpi[cpi["year"] >= 2020].groupby("state")["inflation_yoy_pct"].mean().round(2)
print("\nPurata Inflasi YoY Mengikut Negeri (2020-2026):")
print(recent_cpi)
