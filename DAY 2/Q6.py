v=['a','e','i','o','u','A','E','I','O','U']
w=input("Enter the word where we will search the vowels:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('Found vowels=', found)
print('Unique vowels', len(found), 'from the given word=', w)