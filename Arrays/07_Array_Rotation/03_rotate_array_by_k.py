#Left Rotate an Array by K Positions
arr = [10, 20, 30, 40, 50]
k = 2

k = k % len(arr)  # Handle cases where k is larger than the array length

# Reverse the entire array
arr.reverse()
# Reverse the first k elements
arr[:k] = reversed(arr[:k])
# Reverse the remaining elements
arr[k:] = reversed(arr[k:])

print("Left Rotated Array by", k, "positions:", arr)
