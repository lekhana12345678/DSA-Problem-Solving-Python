#Longest Subarray with Sum at Most K
arr = [2, 1, 3, 2, 1, 1]
k = 7

left = 0
window_sum = 0
max_length = 0

for right in range(len(arr)):
    window_sum += arr[right]

    while window_sum > k:
        window_sum -= arr[left]
        left += 1

    max_length = max(max_length, right - left + 1)

print("Longest Subarray Length:", max_length)
