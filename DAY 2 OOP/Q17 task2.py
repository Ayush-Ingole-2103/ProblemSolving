char = input("Enter any character: ")

if len(char) != 1:
    print("Please enter exactly one character.")
elif char >= 'A' and char <= 'Z':
    print(char," is an uppercase letter.")
elif char >= 'a' and char <= 'z':
    print(char," is a lowercase letter.")
elif char >= '0' and char <= '9':
    print(char, " is a digit.")
else:
    print(char , "is a special symbol.")
