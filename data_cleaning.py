import pandas as pd
import numpy as np
import os

# LOAD DATASET
try:
    df = pd.read_excel(
        r"C:/Users/shaik/OneDrive/Documents/interactive-dashboard-development/data/raw/dashboard_data.xlsx"
    )

    print("===== ORIGINAL DATA =====")
    print(df.head())

except Exception as e:
    print("Error Loading File:", e)
    exit()

# REMOVE DUPLICATES
df = df.drop_duplicates()

# HANDLE MISSING VALUES
for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].mean())

for col in df.select_dtypes(include='object').columns:
    if not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

# CLEAN TEXT
df.columns = df.columns.str.strip()

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype(str).str.strip()

# SAVE CLEANED DATA
output_folder = r"C:\Users\shaik\OneDrive\Documents\interactive-dashboard-development\DATA\cleaned"

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder,
    "cleaned_dashboard_data.xlsx"
)

df.to_excel(output_file, index=False)

print("\nData Cleaning Completed Successfully")
print("Cleaned file saved successfully")
