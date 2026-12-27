"""
2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

"""
partitions = swaps = 0

def quick_sort(a):
    global partitions, swaps

    if len(a) <= 1:                     #if the list contains zero or one element it is already sorted
        return a

    partitions += 1           
    pivot = a[0]                        #first element as pivot
    i = 0

    for j in range(1, len(a)):          #to traverse array
        if a[j] <= pivot:               #comparison with pivot
            i += 1
            if i != j:
                a[i], a[j] = a[j], a[i]
                swaps += 1    
    if i != 0:
        a[0], a[i] = a[i], a[0]
        swaps += 1            

    return quick_sort(a[:i]) + [a[i]] + quick_sort(a[i+1:])   #left part + pivot + right part

a = list(map(int, input("Enter elements: ").split()))

print("Sorted:", quick_sort(a))
print("Partitions:", partitions)
print("Swaps:", swaps)










#___________________________________________________________________________________________
# def quick_sort(a):
#     if len(a) <= 1:
#         return a
#     pivot = a[0]
#     left = [x for x in a[1:] if x <= pivot]
#     right = [x for x in a[1:] if x > pivot]
#     return quick_sort(left) + [pivot] + quick_sort(right)

# a = list(map(int, input("Enter elements: ").split()))
# print(quick_sort(a))
