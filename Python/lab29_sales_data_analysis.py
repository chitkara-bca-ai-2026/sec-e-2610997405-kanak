import os

import pandas as pd

FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sales_data.csv")

print("=" * 52)
print("SALES DATA ANALYSIS".center(52).rstrip())
print("=" * 52)

df = pd.read_csv(FILENAME)

print("\n--- 1. All Sales Transactions ---")
print(df.to_string(index=False))
print(f"\nDataset Shape: {df.shape}")
print("First 5 Rows :")
print(df.head().to_string(index=False))

min_amt = float(input("\nEnter minimum amount to filter: "))
result = df[df["Amount"] >= min_amt]
print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
print(result.to_string(index=False) if not result.empty else "No matching transactions.")
print(f"Total Matching Records: {len(result)}")

city = input("\nEnter City name to filter: ").strip()
result = df[(df["City"] == city) & (df["Amount"] >= min_amt)]
print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
print(result.to_string(index=False) if not result.empty else "No matching transactions.")
print(f"Total Matching Records: {len(result)}")
print("=" * 52)
