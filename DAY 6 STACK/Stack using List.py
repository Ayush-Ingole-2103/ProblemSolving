#stack using list
class Stack:

    def __init__(self,data):
        self.stacksize = data
        self.myStack = []


    def isFull(self):
        if len(self.myStack) == self.stacksize:
            return True
        else:
            return False


    def isEmpty(self): #it is used for pop and peek operation to check whether 
        if len(self.myStack) == 0:   #stack is empty or not and display
        #if self.stacksize == []: #if condition to check empty can be also written like this
            return True
        else:
            return False

    def push(self,value):
        if self.isFull():
            print("Stack is full")
        else:
            self.myStack.append(value)
            #print(f"{value} pushed to stack")
            #print("Stack after push operation: ", self.myStack)
            print("Value is Pushed to stack")

    # def pop(self):
    #     if self.isEmpty():
    #         print("Stack is empty")
    #     else:
    #         element = self.myStack.pop()
    #         print(f"{element} popped from stack")

    # def peek(self):
    #     if self.isEmpty():
    #         print("Stack is empty")
    #     else:
    #         print(f"Top element is: {self.myStack[-1]}")

size = int(input("Enter the size of stack: "))
obj = Stack(size)


while True:
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. isEmpty")
    print("5. isFull")
    print("6. Delete Stack")
    print("7. Display")
    print("8. Exit")
    choice = int(input("Enter your choice: "))


    if choice == 1:
        value = int(input("Enter the value to be pushed: "))
        obj.push(value)

