# nums = [0, 1, 0, 3, 12]

# non_zeros = [n for n in nums if n != 0]
# result = non_zeros + [0] * (len(nums) - len(non_zeros))

# print(result)  # [1, 3, 12, 0, 0]
#------------------------------------------
A = [0, 1, 0, 3, 12]

for value in A: #i=2 #[1,3,12,0,0]
    if value == 0:
        A.remove(value)
        A.append(value)

print(A)