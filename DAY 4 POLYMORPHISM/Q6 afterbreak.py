# Custom input from the photo
n = 6
k = 13
prices = [10, 15, 23, 14, 2, 15]

count = 0

# Compare every product pair (i, j) where j > i
for i in range(n):
    for j in range(i + 1, n):
        diff = prices[i] - prices[j]
        if diff < 0:
            diff = -diff  # Make the difference positive

        if diff == k:
            count = count + 1

print(count)
