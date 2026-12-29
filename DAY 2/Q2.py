name = "prashantjha"#initializing the string
result = "" #empty string for UC

for char in name:#iterating through the string
    if char not in result:#checking if the character is already in the result string
        result += char#adding the character to the result string

print(result)