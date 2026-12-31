#Remove Duplicates from a Sorted Array
arr = [1, 1, 2, 3, 3, 4, 5, 5]

if not arr:
    print("Array is empty")
else:
    i = 0
    for j in range(1, len(arr)):
        if arr[i] != arr[j]:
            i += 1
            arr[i] = arr[j]
    print("Array after removing duplicates:", arr[:i + 1])
