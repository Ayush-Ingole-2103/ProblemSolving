data = input("Enter the number: ").strip() #578378923  5 7 8 3 7 8 9 2 3
unique = []
repeated = []
for i in data:
    if i not in unique:
        unique.append(i)
    else:
        repeated.append(i)
print(len(repeated))