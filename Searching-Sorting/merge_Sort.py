"""
1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

"""
partitions = swaps = 0

def merge_sort(a):
    global partitions, swaps

    if len(a) <= 1:
        return a

    partitions += 1          
    middle = len(a) // 2            #floor division to find mid

    left = merge_sort(a[:middle])       #for the left part of the list
    right = merge_sort(a[middle:])      #for the right part of list
    result = []

    while left and right:
        if left[0] <= right[0]:
            result.append(left.pop(0))          #if element less then left and greater than 
                                                #right then it will append on the start of left list
        else:
            result.append(right.pop(0))         #else it will append on right list
            swaps += 1    

    return result + left + right

a = [28, 17, 44, 5, 10, 81, 11]

print("Sorted:", merge_sort(a))
print("Partitions:", partitions)
print("Swaps:", swaps)


















"""
partitions = 0
comparisons = 0

class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

def merge(l, r):
    global comparisons

    if not l or not r:      #return remaining list if one is empty
        return l or r

    comparisons += 1        

    
    if l.data > r.data:     #to keep smaller node on the left
        l, r = r, l

    l.next = merge(l.next, r)
    return l

def merge_sort(h):
    global partitions

    if not h or not h.next:     #stop if zero or one node exists
        return h

    s, f = h, h.next

    while f and f.next:           #to find middle node
        s = s.next
        f = f.next.next

    m = s.next
    s.next = None

    partitions += 1         

    return merge(merge_sort(h), merge_sort(m))        #sort and merge both halves

h = None                #create empty linked list

for x in reversed(list(map(int, input("Enter elements: ").split()))):
    h = Node(x, h)

h = merge_sort(h)  #sort linked list

print("Sorted elements:")
while h:
    print(h.data, end=" ")
    h = h.next
print("\nTotal partitions:", partitions)
print("Total comparisons:", comparisons)
"""


