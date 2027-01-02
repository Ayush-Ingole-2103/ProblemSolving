#stack using list

import sys

class Stack:
#========================================================================================================
  
    def __init__(self,data):
        self.stacksize = data
        self.myStack = []

#========================================================================================================

    def isFull(self):
        if len(self.myStack) == self.stacksize:
            return True
        else:
            return False

#========================================================================================================

    def isEmpty(self): #it is used for pop and peek operation to check whether 
        if len(self.myStack) == 0:   #stack is empty or not and display
        #if self.stacksize == []: #if condition to check empty can be also written like this
            return True
        else:
            return False

#========================================================================================================

    def push(self,value):
        if self.isFull():
            print("Stack is full")
        else:
            self.myStack.append(value)
            #print(f"{value} pushed to stack")
            #print("Stack after push operation: ", self.myStack)
            print("Value is Pushed to stack")

#========================================================================================================
 
    def display(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Stack elements are:== ", self.myStack)

#========================================================================================================

    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            #element = self.myStack.pop()
            print(self.myStack.pop(), "popped from stack")

#========================================================================================================

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top element is:== ", self.myStack[-1])

#========================================================================================================

    def deleteStack(self):
        del self.myStack
        print("Stack deleted")

#========================================================================================================

size = int(input("Enter the size of stack: "))
obj = Stack(size)

#========================================================================================================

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

#========================================================================================================

    if choice == 1:
        value = int(input("Enter the value to be pushed: "))
        obj.push(value)
#========================================================================================================
    elif choice == 2:
        obj.pop()
#========================================================================================================
    elif choice == 3:
        obj.peek()
#========================================================================================================
    elif choice == 4:
        if obj.isEmpty():
            print("Stack is empty")
        else:
            print("Stack is not empty")
#========================================================================================================
    elif choice == 5:
        if obj.isFull():
            print("Stack is full")
        else:
            print("Stack is not full")
#========================================================================================================
    elif choice == 6:
        obj.deleteStack()
        break
#========================================================================================================
    elif choice == 7:
        obj.display()
#========================================================================================================
    elif choice == 8:
        print("Exiting...")
        break
        # sys.exit() can be used to exit the program too
#========================================================================================================

# #                    Time Complexity         Space Complexity
# #Push                    O(1)                         O(1)
# Pop                      O(1)                         O(1)
# Peek                     O(1)                         O(1)
# isEmpty                  O(1)                         O(1)
# isFull                   O(1)                         O(1)
# Delete Stack             O(1)                         O(1)

#========================================================================================================