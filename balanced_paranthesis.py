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

opening = ["(", "{", "["]
closing = [")", "}", "]"]


def balanced(givenStr):
    myStack = Stack()

    for i in givenStr:
        if i in opening:
            myStack.push(i)
        else:
            index = closing.index(i)
            if myStack.isEmpty and opening[index] == myStack.peek():
                myStack.pop()
            else:
                return "unbalanced"
            
    if myStack.isEmpty():
        return "balanced"
    
    return "unbalanced"

myStr = "{([)]}"
print(balanced(myStr))
