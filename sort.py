def min_index(arr):
    n = len(arr)
    for i in range(0, n - 1):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            # temp = arr[i]
            # arr[i] = arr[min_idx]
            # arr[min_idx] = temp
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

test_arr = [5, 2, 9, 1, 15, 6]

# print("test_arr:", test_arr)
# foo = min_index(test_arr)
# print(foo)

# insertion sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        for j in range(i, 0 , -1):
            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
    return arr

before = [31, 5, 19, 12, 15]

print("before:", before)
after =  insertion_sort(before)
print("after:", after)