import numpy as np

n = int(input().strip())
elements = list(map(int, input().strip().split()))[:n]
arr = np.array(elements)

print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")
print("Elements at odd indices (1, 3, 5, ...):", arr[1::2])
print("Array after adding 5:", arr + 5)
