# Create a tree node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None

# Insert a new node
def insert(r, x):
    if not r:
        return Node(x)  # Create new node

    if x < r.data:
        r.left = insert(r.left, x)  # Go left
    else:
        r.right = insert(r.right, x)  # Go right

    return r

# Inorder traversal: Left, Root, Right
# Returns values in ascending order
def inorder(r):
    if not r:
        return []

    return inorder(r.left) + [r.data] + inorder(r.right)

# Search for a particular score
def search(r, x):
    if not r:
        return False  # Not found

    if r.data == x:
        return True   # Found

    if x < r.data:
        return search(r.left, x)

    return search(r.right, x)

# Delete a node
def delete(r, x):
    if not r:
        return None

    # Find the node to delete
    if x < r.data:
        r.left = delete(r.left, x)

    elif x > r.data:
        r.right = delete(r.right, x)

    else:
        # No left child
        if not r.left:
            return r.right

        # No right child
        if not r.right:
            return r.left

        # Two children: find inorder successor
        r.data = min(inorder(r.right))

        # Delete original successor node
        r.right = delete(r.right, r.data)

    return r


# Main program
root = None  # Initially empty tree

scores = [45,78,32,89,56,92,67,34,85,73,61,98]

# Insert all scores into BST
for x in scores:
    root = insert(root, x)

# Store sorted scores in a list
a = inorder(root)

print("Ascending:", a)
print("Highest:", max(a))
print("Lowest:", min(a))

# Count scores greater than 50
print("Above 50:", len([x for x in a if x > 50]))

# Search for score 67
print("Found:", search(root, 67))

# Delete score 67
root = delete(root, 67)

# Get updated scores after deletion
a = inorder(root)

print("After deletion:", a)

# Average of remaining scores
print("Average:", sum(a)/len(a))