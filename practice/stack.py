# class Stack:
#     def __init__(self):
#         self.s = []

#     def push(self, id):
#         self.s.append(id)

#     def pop(self):
#         if self.s:
#             print("Cancelled:", self.s.pop())
#         else:
#             print("Stack empty")

#     def display(self):
#         print(self.s[::-1])

#     def search(self, id):
#         print("Found" if id in self.s else "Not found")

#     def count(self):
#         print("Total:", len(self.s))

# # Main program
# s = Stack()
# s.push(101)
# s.push(102)
# s.push(103)

# s.display()
# s.pop()
# s.search(102)
# s.count()


class Stack:
    def __init__(self):
        self.s = []

    # Insert element
    def push(self, x):
        self.s.append(x)

    # Remove last element
    def pop(self):
        if self.s:
            print("Removed:", self.s.pop())

    # Display elements
    def display(self):
        print(self.s[::-1])

    # Display top element
    def peek(self):
        if self.s:
            print(self.s[-1])

    # Search element
    def search(self, x):
        print(x in self.s)

    # Count elements
    def count(self):
        print(len(self.s))

# Main program
s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
s.pop()
s.peek()
s.search(20)
s.count()