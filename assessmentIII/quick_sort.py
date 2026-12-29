# def quick_sort(a):
#     if len(a)<=1:
#         return a

#     p=a[0]
#     l=[x for x in a[1:] if x<=p]
#     r=[x for x in a[1:] if x>p]

#     return quick_sort(l) + [p] + quick_sort(r)

# a = list(map(int, input ("Enter elements:").split()))
# print("Sorted",quick_sort(a))

paritions=swaps=0
def quick_sort(a):

    global paritions,swaps

    if len(a)<=1:
        return a
    
    paritions+=1
    p = a[0]
    l=[x for x in a[1:]if x<=p]
    r=[x for x in a[1:]if x>p]

    if l:
        swaps+=1
    return quick_sort(l) + [p] + quick_sort(r)

a = list(map (int, input("Enter elemets:").split()))
print("Sorted",quick_sort(a))
print("Partitions",paritions)
print("Swaps",swaps)