import numpy as np

print("=" * 48)
print("DATA ANALYSIS & VARIATION TOOL".center(48).rstrip())
print("=" * 48)

n = int(input("How many values do you want to analyze? "))
while n <= 0:
    n = int(input("Enter a number greater than 0: "))
data = np.array([float(input(f"Enter value {i + 1}: ")) for i in range(n)])
mean = np.mean(data)
std = np.std(data)

print("\n--- Dataset Summary ---")
print(f"Values Entered     : {data}")
print(f"Total Count        : {data.size}")
print(f"Sum                : {np.sum(data):.2f}")
print(f"Mean (Average)     : {mean:.2f}")
print(f"Minimum            : {np.min(data):.2f}")
print(f"Maximum            : {np.max(data):.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)     : {np.var(data):.2f}")
print(f"Std Deviation (std): {std:.2f}")
if std < 10:
    insight = "Low variation (values stay close to the mean)."
else:
    insight = "High variation (values are widely spread out)."
print(f"Spread Insight     : {insight}")

above = data[data > mean]
print("\n--- Values Above Mean ---")
print(f"Above-Mean Values  : {above}")
print(f"Count Above Mean   : {above.size}")
print("=" * 48)
