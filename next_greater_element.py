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

def nextGreater(givenNum):
    ans = [-1] * len(givenNum)
    myStack = Stack()

    for i in range(len(givenNum)):
        if myStack.isEmpty() or givenNum[i] <= myStack.peek()[0]:
            myStack.push((givenNum[i], i))
        else:
            while not myStack.isEmpty() and myStack.peek()[0] < givenNum[i]:
                removed = myStack.pop()
                ans[removed[1]] = givenNum[i]
            myStack.push((givenNum[i], i))
    return ans

givenNum = [4, 5, 2, 25]
print(nextGreater(givenNum))  # [5, 25, 25, -1]