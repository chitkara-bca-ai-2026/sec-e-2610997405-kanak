import os

import pandas as pd

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "campus_sales.csv")

print("=" * 58)
print("STATISTICAL DATA ANALYSIS".center(57).rstrip())
print("=" * 58)

df = pd.read_csv(FILENAME)
columns = ["Units_Sold", "Revenue"]

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
for col in columns:
    print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")

col = input("\nSelect column (Units_Sold / Revenue): ").strip()
while col not in columns:
    print("[ERROR] Please type Units_Sold or Revenue.")
    col = input("Select column (Units_Sold / Revenue): ").strip()

print(f"\n--- Summary for '{col}' ---")
print(f"Mean Value   : {df[col].mean():.2f}")
print(f"Maximum Value: {df[col].max()}")
print(f"Minimum Value: {df[col].min()}")

print("\n--- Record with Highest Value ---")
print(df.loc[df[col].idxmax()].rename(None).to_string())

print("\n--- Record with Lowest Value ---")
print(df.loc[df[col].idxmin()].rename(None).to_string())
print("=" * 58)
