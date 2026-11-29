from pathlib import Path
import pandas as pd

raw_dir = Path("data/raw")
for name in ["cpi_2d_state.csv", "formal_wages_state.csv", "hies_state.csv", "lifetables_state.csv", "wages_age.csv", "wages_state.csv"]:
    df = pd.read_csv(raw_dir / name)
    print("=" * 60)
    print(f"SEMAK NILAI: {name}")
    print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0])
    if "date" in df.columns:
        print(f"Julat tarikh: {df['date'].min()} -> {df['date'].max()}")
    for col in ["state", "sex", "age", "division"]:
        if col in df.columns:
            vals = df[col].dropna().unique()
            print(f"{col} ({len(vals)} unik): {vals[:15]}")
