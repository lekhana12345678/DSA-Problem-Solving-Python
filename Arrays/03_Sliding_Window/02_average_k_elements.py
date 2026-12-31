#Average of Every K Consecutive Elements
arr = [2, 4, 6, 8, 10]
k = 3

window_sum = sum(arr[:k])
averages = [window_sum / k]

for i in range(k, len(arr)):
    window_sum += arr[i]
    window_sum -= arr[i - k]
    averages.append(window_sum / k)

print("Window Averages:", averages)

