arr = [3,2,3,1,2,4]
found=[]
for i in arr:
    if i in arr:
        if i not in found:
            found.append(i)

print(found)