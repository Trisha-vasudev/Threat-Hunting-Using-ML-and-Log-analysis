
import pandas as pd
from pathlib import Path
# Dataset folder location
DATA_DIR = Path("datasets")

# Existing project datasets
files = [
    "processed_logon.csv",
    "final_processed_device.csv",
    "final_processed_file.csv",
    "final_processed_ldap.csv",
    "final_processed_psychometric.csv"
]

# Inspect available datasets
for file in files:
    file_path = DATA_DIR / file

    print("\nDataset:", file)

    if file_path.exists():
        df = pd.read_csv(file_path, nrows=5)

        print("Columns:", list(df.columns))
        print("Preview:")
        print(df.head(2))
    else:
        print("Dataset not found:", file_path)
