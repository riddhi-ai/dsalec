# def quick_sort(a):
#     if len(a)<=1:
#         return a

#     p=a[0]
#     l=[x for x in a[1:] if x<=p]
#     r=[x for x in a[1:] if x>p]

#     return quick_sort(l) + [p] + quick_sort(r)

# a = list(map(int, input ("Enter elements:").split()))
# print("Sorted",quick_sort(a))

# paritions=swaps=0
# def quick_sort(a):

#     global paritions,swaps

#     if len(a)<=1:
#         return a
    
#     paritions+=1
#     p = a[0]
#     l=[x for x in a[1:]if x<=p]
#     r=[x for x in a[1:]if x>p]

#     if l:
#         swaps+=1
#     return quick_sort(l) + [p] + quick_sort(r)

# a = list(map (int, input("Enter elemets:").split()))
# print("Sorted",quick_sort(a))
# print("Partitions",paritions)
# print("Swaps",swaps)

# swaps=paritions=0
# def quick_sort(a):
#     global paritions,swaps
#     if len(a)<=1:
#         return a
    
#     paritions+=1
#     pivot=a[0]
#     left=[x for x in a [1:]if x<= pivot]
#     right=[x for x in a [1:] if x>pivot]

#     swaps+=1
#     return quick_sort(left)+[pivot]+quick_sort(right)

# a=list(map(int,input("Enter elements:").split()))
# print(quick_sort(a))
# print(paritions)
# print(swaps)

partitions=swaps=0   
def quick_sort(a):
    global partitions,swaps
    if len(a)<=1:
        return a
    partitions+=1
    pivot=a[0]
    left=[x for x in a[1:] if x<=pivot]
    right=[x for x in a[1:] if x>pivot]

    swaps+=1
    return quick_sort(left)+[pivot]+quick_sort(right)

a=list(map(int, input("Enter elements:").split()))
print(quick_sort(a))
print(partitions)
print(swaps)