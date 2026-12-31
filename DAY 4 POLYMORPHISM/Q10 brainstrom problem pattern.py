n = 5
for i in range(1, n + 1):
    for j in range(n, 0, -1):
        if i + j == n + 1 and i != j:
            print(i,"  ",j)
print()
for i,j in zip(range(1,6),range(5,0,-1)):
    if i == 3 and j == 3:
        continue
    print(i,"  ",j)