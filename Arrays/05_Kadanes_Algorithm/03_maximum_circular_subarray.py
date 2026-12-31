#Maximum Circular Subarray Sum
arr = [5, -3, 5]

total_sum = sum(arr)

current_max = max_sum = arr[0]
current_min = min_sum = arr[0]

for num in arr[1:]:
    current_max = max(num, current_max + num)
    max_sum = max(max_sum, current_max)

    current_min = min(num, current_min + num)
    min_sum = min(min_sum, current_min)

if max_sum < 0:
    result = max_sum
else:
    result = max(max_sum, total_sum - min_sum)

print("Maximum Circular Subarray Sum:", result)

