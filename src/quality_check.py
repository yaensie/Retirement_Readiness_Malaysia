from pathlib import Path
import pandas as pd

proc_dir = Path("data/processed")
report_path = proc_dir / "data_quality_report.txt"
lines = ["DATA QUALITY REPORT - RETIREMENT READINESS MALAYSIA", "=" * 60]

for csv_path in sorted(proc_dir.glob("*.csv")):
    df = pd.read_csv(csv_path)
    lines.append(f"\nFile: {csv_path.name}")
    lines.append(f"Shape (rows, cols): {df.shape}")
    if "year" in df.columns:
        lines.append(f"Years: {int(df['year'].min())} to {int(df['year'].max())} (count={df['year'].nunique()})")
    if "state" in df.columns:
        states = sorted(df["state"].dropna().unique().tolist())
        lines.append(f"States ({len(states)}): {', '.join(states)}")
    if "age" in df.columns:
        ages = df["age"].dropna().unique().tolist()
        lines.append(f"Age groups ({len(ages)}): {', '.join(str(a) for a in ages)}")
    missing = df.isna().sum()
    missing_nonzero = missing[missing > 0]
    if len(missing_nonzero) == 0:
        lines.append("Missing values: None")
    else:
        details = ", ".join(f"{col}={int(cnt)}" for col, cnt in missing_nonzero.items())
        lines.append(f"Missing values: {details}")

report_text = "\n".join(lines)
report_path.write_text(report_text, encoding="utf-8")
print(report_text)
