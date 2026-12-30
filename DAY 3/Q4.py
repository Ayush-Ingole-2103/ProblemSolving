arr = [3, -2, 7, -1, 0, 5, -4]
pcount = 0
ncount = 0

for i in arr:
    if i >= 0:
        pcount += 1
    elif i < 0:
        ncount += 1

print("Positive:", pcount)
print("Negative:", ncount)
