import sys

def add():
    v1 = int(input("Enter First Value: "))
    v2 = int(input("Enter Second Value: "))
    print("Add=", v1+v2)

def sub():
    v1 = int(input("Enter First Value: "))
    v2 = int(input("Enter Second Value: "))
    print("Sub=", v1-v2)

def mul():
    v1 = int(input("Enter First Value: "))
    v2 = int(input("Enter Second Value: "))
    print("Mul=", v1*v2)

def div():
    v1 = int(input("Enter First Value: "))
    v2 = int(input("Enter Second Value: "))
    print("Div=", v1/v2)


while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print()
    choice = int(input("Enter your choice:"))
    if choice ==1:
        add()
    elif choice ==2:
        sub()
    elif choice ==3:
        mul()
    elif choice ==4:
        div()
    elif choice ==5:
        sys.exit()
