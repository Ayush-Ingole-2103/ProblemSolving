#palindrome check code using loop
name = "AYUSH"
reversed_string = ""
for i in name:
    reversed_string = i + reversed_string
if name == reversed_string:
    print("The string is a palindrome.")
else:
    print("NOT PALINDROME")




# name = "racecar"
# if name == name[::-1]:  # COMPARING THE STRING WITH REVERSED STRING USING SLICING
#     print("The string is a palindrome.")
# else:
#     print("NOT PALINDROME")