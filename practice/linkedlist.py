class Node:
    def __init__(self, data):
        self.data = data       # Store value
        self.next = None       # Next node

class SLL:
    def __init__(self):
        self.head = None       # Empty list

    def insert(self, x):
        n = Node(x)            # Create node
        n.next = self.head     # Connect node
        self.head = n          # Change head

    def display(self):
        t = self.head
        while t:
            print(t.data, end=" ")
            t = t.next         # Move forward
        print()

    def search(self, x):
        t = self.head
        while t:
            if t.data == x:
                return t       # Return found node
            t = t.next

    def update(self, old, new):
        t = self.search(old)
        if t:
            t.data = new       # Update value

    def delete(self, x):
        t = self.head
        p = None

        while t and t.data != x:
            p = t              # Previous node
            t = t.next         # Current node

        if not t:
            return             # Not found

        if p:
            p.next = t.next    # Delete middle/last
        else:
            self.head = t.next # Delete first

# Main program
s = SLL()
s.insert(10)
s.insert(20)
s.insert(30)

s.display()
print("Found" if s.search(20) else "Not Found")
s.update(10, 50)
s.display()
s.delete(20)
s.display()


# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next= None

# class SLL:
#     def __init__(self):
#         self.head=None

#     def insert(self,x):
#         n = Node(x)
#         n.next=self.head
#         self.head=n

#     def display(self):
#         t = self.head
#         while t:
#            print(t.data)
#            t=t.next

#     def search (self,x):
#         t = self.head
#         while t:
#             if t.data == x:
#                 return t
#             t = t.next

#     def update(self,old,new):
#         t= self.search(old)
#         if t :
#             t.data = new

#     def delete(self, x):
#         t = self.head
#         p = None

#         # Find the node to delete
#         while t and t.data != x:
#             p = t
#             t = t.next

#         # If value not found
#         if not t:
#             print("Not Found")
#             return

#         # Delete the node
#         if p:
#             p.next = t.next
#         else:
#             self.head = t.next

#         print("Deleted:", x)


# s = SLL()
# s.insert(32)
# s.insert(90)
# s.insert(67)
# s.display()
# print("Node Found" if s.search(67) else "Not Found")
# s.update(32,87)
# s.display()
# s.delete(90)
# s.display


