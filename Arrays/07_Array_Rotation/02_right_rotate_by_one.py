#Right Rotate an Array by One Position
arr = [10, 20, 30, 40, 50]

last = arr[-1]

for i in range(len(arr) - 1, 0, -1):
    arr[i] = arr[i - 1]

arr[0] = last

print("Right Rotated Array:", arr)
