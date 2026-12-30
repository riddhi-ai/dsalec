# def Binary_Search(a, key):
#     r, h = 0, len(a)-1           # First and last index

#     while r <= h:
#         m = (r+h)//2             # Find middle index

#         if a[m] == key:          # Element found
#             return m
#         elif a[m] < key:
#             r = m+1              # Search right half
#         else:
#             h = m-1              # Search left half

#     return -1                    # Not found

# a = list(map(int, input("Enter sorted elements: ").split()))
# key = int(input("Search element: "))

# print("Index:", Binary_Search(a, key))


def Binary_Search(a, key):
    r, h = 0, len(a)-1           # First and last index

    while r <= h:
        m = (r+h)//2             # Find middle index

        if a[m] == key:          # Element found
            return m
        elif a[m] < key:
            r = m+1              # Search right half
        else:
            h = m-1              # Search left half

    return -1                    # Not found

a = list(map(int, input("Enter sorted elements: ").split()))
key = int(input("Search element: "))

print("Index:", Binary_Search(a, key))