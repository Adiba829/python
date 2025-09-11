class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class Stack:
    def __init__(self):
        self.head = Node("head")
        self.size = 0

    def getSize(self):
        return self.size

    def isEmpty(self):
        return self.size == 0

    def push(self, val):
        temp = Node(val)
        temp.next = self.head.next
        self.head.next = temp
        self.size += 1

    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        remove = self.head.next
        self.head.next = self.head.next.next
        self.size -= 1
        return remove.val

    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.head.next.val
    
myStack = Stack()  # instantiate the class properly

myStack.push(1)
myStack.push(2)
myStack.push(3)

print(myStack.getSize())  # 3
print(myStack.peek())     # 3
print(myStack.pop())      # 3
print(myStack.pop())      # 2
print(myStack.pop())      # 1
print(myStack.pop())      # Stack is empty

