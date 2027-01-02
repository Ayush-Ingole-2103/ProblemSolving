#Syntax Error
#Runtime Error ==> exception ===> exception handling

#========================================================================================================

# a = int(input("Enter value of A :"))
# b = int(input("Enter value of B :"))
# try:
#     print(a/b)
# except:
#     print("Error: Division by zero is not allowed.")

#========================================================================================================

# a = int(input("Enter value of A :"))
# b = int(input("Enter value of B :"))
# try:
#     print(a/b)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

#========================================================================================================

# a = int(input("Enter value of A :"))
# b = int(input("Enter value of B :"))
# try:
#     print(a/b)
# except ZeroDivisionError as ZE:
#     print("Error: Division by zero is not allowed.")
#     print(ZE)

#========================================================================================================

#MULTIPLE EXCEPTION BLOCK USING MULTIPLE EXCEPTIONS

# try:
#     a = int(input("Enter value of A :"))
#     b = int(input("Enter value of B :"))
#     print(a/b)
# except ZeroDivisionError as ZE:
#     print("Error: Division by zero is not allowed.")
#     print(ZE)
# except ValueError as VE:
#     print("Error: Invalid input. Please enter numeric values.")
#     print(VE)


#========================================================================================================

#COMBINNED EXCEPT BLOCK FOR MULTIPLE EXCEPTIONS
# try:
#     a = int(input("Enter value of A :"))
#     b = int(input("Enter value of B :"))
#     print(a/b)
# except (ZeroDivisionError, ValueError):
#     print("Error: Division by zero is not allowed.")
#     print("Error: Invalid input. Please enter numeric values.")
    
#========================================================================================================

#DEFAULT EXCEPT BLOCK : IT SHOULD BE USED AT THE END OF ALL EXCEPT BLOCKS

# try:
#     a = int(input("Enter value of A :"))
#     b = int(input("Enter value of B :"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")
# except:
#     print("you are getting some error")

#========================================================================================================

#NESTED TRY EXCEPT BLOCK :

# try:
#     a = int(input("Enter value of A :"))
#     b = int(input("Enter value of B :"))
#     try:
#         print(a/b)
#     except ZeroDivisionError:
#         print("Error: Division by zero is not allowed.")
# except:
#     print("you are getting some error")

#========================================================================================================

try:
    a = int(input("Enter value of A :"))
    b = int(input("Enter value of B :"))
    print(a/b)
except (ZeroDivisionError, ValueError):
    print("Please Check Your Code.")
finally:
    print("This block will always execute.")

#========================================================================================================


#========================================================================================================
