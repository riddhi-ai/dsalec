class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None

def insert(r, x):
    if not r:
        return Node(x)
    if x < r.data:
        r.left = insert(r.left, x)
    else:
        r.right = insert(r.right, x)
    return r

def inorder(r):
    if not r:
        return []
    return inorder(r.left) + [r.data] + inorder(r.right)

def search(r, x):
    if not r:
        return False
    if r.data == x:
        return True
    if x < r.data:
        return search(r.left, x)
    return search(r.right, x)

def delete(r, x):
    if not r:
        return None
    if x < r.data:
        r.left = delete(r.left, x)
    elif x > r.data:
        r.right = delete(r.right, x)
    else:
        if not r.left:
            return r.right
        if not r.right:
            return r.left

        r.data = min(inorder(r.right))
        r.right = delete(r.right, r.data)
    return r

# Main program
root = None
scores = [45,78,32,89,56,92,67,34,85,73,61,98]

for x in scores:
    root = insert(root, x)

a = inorder(root)

print("Ascending:", a)
print("Highest:", max(a))
print("Lowest:", min(a))
print("Above 50:", len([x for x in a if x > 50]))
print("Found:", search(root, 67))

root = delete(root, 67)
a = inorder(root)

print("After deletion:", a)
print("Average:", sum(a)/len(a))