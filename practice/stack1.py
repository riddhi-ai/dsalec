# class Stack:
#     def __init__(self):
#         self.s=[]

#     def push(self,id):
#         self.s.append(id)

#     def pop(self):
#         if self.s:
#             print("Removed", self.s.pop())

#     def peek(self):
#         if self.s:
#             print("Top is ",self.s[-1])

#     def count(self):
#         print("Total Count:",len(self.s))

#     def display(self):
#         print(self.s[::-1])


# s = Stack()
# s.push(90)
# s.push(10)
# s.push(78)
# s.display()
# s.pop()
# s.display()
# s.count()
# s.peek()

#_______________________________________________________________________________

# class Stack:
#     def __init__(self):
#         self.s=[]

#     def push(self,id):
#         self.s.append(id)

#     def pop(self):
#         if self.s:
#             print("Removed", self.s.pop())

#     def display(self):
#         print(self.s[::-1])

#     def peek(self):
#         if self.s:
#             print ("Top is :",self.s[-1])

#     def count(self):
#         print("Total Count",len(self.s))

#     def search(self,id):
#         print ("Found") if id in self.s else print ("Not Found")

# s = Stack()
# s.push(90)
# s.push(89)
# s.push(78)
# s.display()
# s.pop()
# s.display()
# s.peek()
# s.count()
# s.search(90)

class Stack:
    def __init__(self):
        self.s=[]

    def push(self,id):
        self.s.append(id)

    def pop(self):
        if self.s:
            print("Removed",self.s.pop())

    def search(self,id):
        print("Found" if id in self.s else "Not Found")

    def display(self):
        if self.s:
            print(self.s[::-1])

    def peek(self):
        if self.s:
            print(self.s[-1])

    def count (self):
        print("Count is",len(self.s))

s = Stack()

s.push(54)
s.push(29)
s.push(67)
s.push(90)
s.display()
s.pop()
s.display()
s.peek()
s.search(67)
s.count()