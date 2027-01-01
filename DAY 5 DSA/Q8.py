#input: 6 30 50
# 29 38. 12 48 39 55
#Output: 38 48 39
num = 6
start = 30
end = 50
distances = [29, 38, 12, 48, 39, 55]

# Find distances within the range [start, end]
result = []
for i in range(num):
    d = distances[i]
    if abs(d) >= start and abs(d) <= end:
        result.append(str(d))

# Print output
if len(result) > 0:
    print(" ".join(result))
else:
    print(-1)
