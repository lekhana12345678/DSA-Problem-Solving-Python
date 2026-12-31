#Difference Array Range Update
arr = [1, 2, 3, 4, 5]

n = len(arr)
diff = [0] * (n + 1)

diff[0] = arr[0]

for i in range(1, n):
    diff[i] = arr[i] - arr[i - 1]

left = 1
right = 3
value = 10

diff[left] += value
diff[right + 1] -= value

result = []
current = 0

for i in range(n):
    current += diff[i]
    result.append(current)

print("Updated Array:", result)

