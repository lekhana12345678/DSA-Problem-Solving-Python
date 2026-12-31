#Range Sum Query Using Prefix Sum
arr = [2, 4, 6, 8, 10]

prefix = [0] * (len(arr) + 1)

for i in range(len(arr)):
    prefix[i + 1] = prefix[i] + arr[i]

left = 1
right = 3

result = prefix[right + 1] - prefix[left]

print("Range Sum:", result)

