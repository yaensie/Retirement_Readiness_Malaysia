from pathlib import Path
import pandas as pd

raw_dir = Path("data/raw")
files = sorted(raw_dir.glob("*.csv"))

for csv_path in files:
    print("=" * 60)
    print(f"FAIL: {csv_path.name}")
    df = pd.read_csv(csv_path)
    print(f"Bentuk (baris, kolum): {df.shape}")
    print("Kolum:", list(df.columns))
    print(df.head(3))
