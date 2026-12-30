def Bubble_sort(a):
    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if a[j]>a[j+1]:
                a[j], a[j+1]=a[j+1],a[j]

    return a

a=list(map(int, input("Enter elements").split()))
print(Bubble_sort(a))