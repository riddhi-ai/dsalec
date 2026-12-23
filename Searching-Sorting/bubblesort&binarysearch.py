"""
3. Write a program to accept array elements from user and perform following operations 
          a. Create Bubble_Sort Function to sort given array 
          b. Create Binary_Search  Function to search any elements in the data set

"""
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

# Bubble Sort
def Bubble_Sort(h):
    i = h
    while i:
        j = h
        while j.next:
            if j.data > j.next.data:
                temp = j.data
                j.data = j.next.data
                j.next.data = temp
            j = j.next
        i = i.next

# Binary Search
def Binary_Search(a, x):
    l, h = 0, len(a)-1

    while l <= h:
        m = (l+h)//2

        if a[m] == x:
            return m
        elif a[m] < x:
            l = m+1       #to search in right half
        else:
            h = m-1       #to search in left half

    return -1

# Create linked list
h = None
for x in reversed(list(map(int, input("Enter elements: ").split()))):
    h = Node(x, h)

# Sort linked list
Bubble_Sort(h)

# Convert sorted linked list into array
a = []
while h:
    a.append(h.data)
    h = h.next

print("Sorted:", a)

# Search element
x = int(input("Enter search element: "))
print("Index:", Binary_Search(a, x))










# __________________________________________________________________________________________
# #a
# class Node:
#     def __init__(self, data, next=None):
#         self.data = data      # Store value
#         self.next = next      # Store next node

# def Bubble_Sort(h):
#     i = h                     # Start from first node

#     while i:                  # Outer loop for passes
#         j = h                 # Start each pass from head

#         while j.next:         # Compare adjacent nodes
#             if j.data > j.next.data:

#                 # Swap values using temp
#                 temp = j.data
#                 j.data = j.next.data
#                 j.next.data = temp

#             j = j.next        # Move to next node

#         i = i.next            # Move to next pass

# # Create empty linked list
# h = None

# # Accept elements and create nodes
# for x in reversed(list(map(int, input("Enter elements: ").split()))):
#     h = Node(x, h)            # Insert node at beginning

# # Sort linked list
# Bubble_Sort(h)

# # Display sorted linked list
# while h:
#     print(h.data, end=" ")
#     h = h.next


# #b
# def Binary_Search(a, x):
#     l, h = 0, len(a)-1
#     while l <= h:
#         m = (l+h)//2
#         if a[m] == x:
#             return m
#         elif a[m] < x:
#             l = m+1   #If the middle element is smaller than x search in the right half
#         else:
#             h = m-1   #If the middle element is smaller than x, search in the left half
#     return -1

# a = list(map(int, input("Enter elements: ").split()))
# Bubble_Sort(a)
# print("Sorted:", a)
# x = int(input("Enter search element: "))
# print("Index:", Binary_Search(a, x))


# # def Bubble_Sort(a):
# #     for i in range(len(a)):
# #         for j in range(len(a)-i-1):
# #             if a[j] > a[j+1]:
# #                 temp = a[j]
# #                 a[j] = a[j+1]
# #                 a[j+1] = temp

