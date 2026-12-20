def last_index(arr, target):
    index = -1
    for i in range(len(arr)):
        if arr[i] == target:
            index = i
    print(index)

arr = [10, 20, 30, 20, 40, 20]
target = 20

last_index(arr, target)