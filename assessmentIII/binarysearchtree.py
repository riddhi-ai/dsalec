class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None

def insert(root, data):
    if root is None:                          # Create node
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)   # Insert left
    else:
        root.right = insert(root.right, data) # Insert right
    return root

def search(root, key):
    if root is None:
        return False                         # Not found
    if root.data == key:
        return True                          # Found
    if key < root.data:
        return search(root.left, key)        # Search left
    return search(root.right, key)           # Search right

def inorder(root):
    if root:
        inorder(root.left)                   # Left
        print(root.data, end=" ")             # Root
        inorder(root.right)                  # Right

def preorder(root):
    if root:
        print(root.data, end=" ")             # Root
        preorder(root.left)                  # Left
        preorder(root.right)                 # Right

def postorder(root):
    if root:
        postorder(root.left)                 # Left
        postorder(root.right)                # Right
        print(root.data, end=" ")             # Root

root = None

a = list(map(int, input("Enter elements: ").split()))

for data in a:
    root = insert(root, data)

print("Inorder:")
inorder(root)

print("\nPreorder:")
preorder(root)

print("\nPostorder:")
postorder(root)

key = int(input("\nSearch element: "))
print("Found" if search(root, key) else "Not found")