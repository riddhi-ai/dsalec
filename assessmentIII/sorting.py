#Divide → Sort → Merge
def Merge_Sort(a):
    if len(a) <= 1:              # Stop recursion
        return a

    m = len(a)//2                # Find middle
    l = Merge_Sort(a[:m])        # Sort left half
    r = Merge_Sort(a[m:])        # Sort right half
    b = []

    while l and r:              # Compare both halves
        if l[0] <= r[0]:
            b.append(l.pop(0))
        else:
            b.append(r.pop(0))

    return b + l + r            # Merge remaining elements

a = list(map(int, input("Enter elements: ").split()))
print("Sorted:", Merge_Sort(a))


#Select pivot → Partition → Sort
def Quick_Sort(a):
    if len(a) <= 1:              # Stop recursion
        return a

    p = a[0]                    # Select first element as pivot
    l = [x for x in a[1:] if x <= p]  # Smaller or equal
    r = [x for x in a[1:] if x > p]   # Greater elements

    return Quick_Sort(l) + [p] + Quick_Sort(r)

a = list(map(int, input("Enter elements: ").split()))
print("Sorted:", Quick_Sort(a))


#Compare adjacent elements → Swap → Repeat
def Bubble_Sort(a):
    for i in range(len(a)):           # Number of passes
        for j in range(len(a)-i-1):   # Compare elements
            if a[j] > a[j+1]:        # Check adjacent elements
                a[j], a[j+1] = a[j+1], a[j]  # Swap

    return a

a = list(map(int, input("Enter elements: ").split()))
print("Sorted:", Bubble_Sort(a))

