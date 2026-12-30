#Read multiple values from the keyboard in Single line:

# a,b = [int(x) for x in input ("Enter 2 Numbers : ").split()]
# print("Product is :", a*b)

# print("====================================")

a,b,c = [float(x) for x in input("Enter 3 Numbers : ").split()]
print("The sum is :", a+b+c)