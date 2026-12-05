class Node:
    def __init__(self, score):
        self.score = score
        self.left = self.right = None

def insert(root, score):
    if root is None:
        return Node(score)
    if score < root.score:
        root.left = insert(root.left, score)
    elif score > root.score:
        root.right = insert(root.right, score)
    return root

def search(root, score):
    while root:
        if score == root.score:
            return True
        if score < root.score:
            root = root.left
        else:
            root = root.right
    return False

root = None
for score in [45, 78, 32, 67]:
    root = insert(root, score)

print("Found" if search(root, 67) else "Not found")