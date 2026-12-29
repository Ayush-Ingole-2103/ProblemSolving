# given an array return an array where each element is the product of all the elements in the array except itself
# logic: use two passes one from the left to right and one from right to left, to calculate products
# input :A=[1, 2, 3, 4]
# expected output: [24, 12, 8, 6]

A = [1, 2, 3, 4]
n = len(A)
result = [1] * n
# First pass:
for i in range(1, n):
    result[i] = result[i - 1] * A[i - 1]
# Second pass:
right_product = 1
for i in range(n - 1, -1, -1):
    result[i] *= right_product
    right_product *= A[i]
print(result)