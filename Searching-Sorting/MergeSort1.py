"""
1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

"""
p = c = 0

def Merge_Sort(a):
    global p, c

    if len(a) <= 1:
        return a

    p += 1                 #count partitions
    mid = len(a)//2         #floor division to find mid

    left = Merge_Sort(a[:mid])          #left part
    right = Merge_Sort(a[mid:])         #right part of list
    result = []

    while left and right:
        c += 1             #count comparisons

        if left[0] <= right[0]:
            result.append(left.pop(0))          #if element less then left and greater than 
                                                #right then it will append on the start of left list
        else:
            result.append(right.pop(0))

    return result + left + right

a = list(map(int, input("Enter elements: ").split()))
# a=[28, 17, 44, 5, 10, 81, 11]
print("Sorted:", Merge_Sort(a))
print("Partitions:", p)
print("Comparisons:", c)