import numpy as np

print("=" * 45)
print("SCIENTIFIC DATA PROCESSING TOOL".center(45).rstrip())
print("=" * 45)

n = int(input("How many readings do you want to enter? "))
while n <= 0:
    n = int(input("Enter a number greater than 0: "))
readings = np.array([float(input(f"Enter reading {i + 1}: ")) for i in range(n)])

print("\n--- Array Details ---")
print(f"Original Readings : {readings}")
print(f"Dimensions (ndim) : {readings.ndim}")
print(f"Shape             : {readings.shape}")
print(f"Total Items (size): {readings.size}")
print(f"Data Type (dtype) : {readings.dtype}")
print(f"Baseline (Zeros)  : {np.zeros(n)}")

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}     : {readings + offset}")
print(f"After multiplying by {factor}: {readings * factor}")
print("=" * 45)
