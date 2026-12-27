class stack:
    def __init__(self):
        self.s=[]

    def push(self,id):
        self.s.append(id)

    def pop(self):
        if self.s:
            print("removed",self.s.pop())

    def display(self):
        print(self.s[::-1])

    def peek(self):
        if self.s:
            print("Top is :",self.s[-1])

    def count(self):
        print("Count is:",len(self.s))

s = stack()
s.push(90)
s.push(76)
s.push(12)
s.display()
s.pop()
s.display()
s.peek()
s.count()