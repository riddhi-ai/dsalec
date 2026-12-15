def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (high + low) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1  # Discard left half
        else:
            high = mid - 1  # Discard right half

    return -1

numbers = [5,9,17,23,25,45,59,63,71,89]
print(binary_search(numbers, 59))
# a = [10, 20, 30, 40, 50]
# key = int(input("Enter element: "))
# low, high = 0, len(a) - 1

# while low <= high:
#     mid = (low + high) // 2
#     if a[mid] == key:
#         print("Found at index", mid)
#         break
#     elif a[mid] < key:
#         low = mid + 1
#     else:
#         high = mid - 1
# else:
#     print("Not found")


