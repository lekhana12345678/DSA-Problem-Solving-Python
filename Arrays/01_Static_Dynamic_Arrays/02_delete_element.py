arr = [10, 20, 30, 40, 50]
position = 2
for i in range(position, len(arr) - 1):
    arr[i] = arr[i + 1]
arr.pop()
print("Updated Array:", arr)
