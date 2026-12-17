import numpy as np


def read_index(prompt):
    text = input(prompt).strip()
    while text not in ("0", "1", "2", "3"):
        print("[ERROR] Index must be from 0 to 3.")
        text = input(prompt).strip()
    return int(text)


print("=" * 48)
print("IMAGE DATA PROCESSING TOOL".center(48).rstrip())
print("=" * 48)

image = np.arange(10, 170, 10).reshape(4, 4)
print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)
print(f"Shape     : {image.shape}")
print(f"Dimensions: {image.ndim}")

print("\n--- 2. Pixel Indexing ---")
print(f"Top-left pixel  [0, 0]  : {image[0, 0]}")
print(f"Bottom-right    [-1, -1]: {image[-1, -1]}")
row = read_index("Enter row index (0-3) to inspect   : ")
col = read_index("Enter column index (0-3) to inspect: ")
print(f"Pixel at ({row}, {col}) = {image[row, col]}")

print("\n--- 3. Slicing & Cropping ---")
col = read_index("Enter column index (0-3) to extract full column: ")
print(f"Column {col} pixels: {image[:, col]}")
crop = image[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:\n", crop)
value = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
crop = np.clip(crop + value, 0, 255)
print("Brightened Crop:\n", crop)
print(f"Original Image Top-Left [0, 0] Still Unchanged: {image[0, 0]}")

print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):\n", image.reshape(2, 8))
print("Transposed (.T):\n", image.T)
flat = image.flatten()
print(f"Flattened Back to 1D: {flat}")
print(f"Flattened Shape     : {flat.shape}")
print("=" * 48)
