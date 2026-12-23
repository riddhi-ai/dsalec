"""
2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

"""
p = s = 0

def Quick_Sort(a, l, h):
    global p, s

    if l < h:
        p += 1              #count partitions
        pivot = a[h]
        i = l - 1

        for j in range(l, h):
            if a[j] <= pivot:
                i += 1
                if i != j:
                    a[i], a[j] = a[j], a[i]
                    s += 1  #count swaps

        if i+1 != h:
            a[i+1], a[h] = a[h], a[i+1]
            s += 1          #count pivot swap

        Quick_Sort(a, l, i)
        Quick_Sort(a, i+2, h)

a = list(map(int, input("Enter elements: ").split()))

Quick_Sort(a, 0, len(a)-1)

print("Sorted:", a)
print("Partitions:", p)
print("Swaps:", s)