name = "ayush"
vowels =("aeiou")
count = 0
consonent = 0
for i in name:
    if i in vowels:
        count += 1
    else:
        consonent += 1

print("VOWELS:" , count)
print("CONSONENT:" , consonent)

 