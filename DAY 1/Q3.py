# Question find the common elements in three arrays
# logic: use three sets to keep track of common elements between arrays
# sample input: [1,2,3] , [2,3,4], [3,4,5]
# expected output [3]

#---------------------------

# array1 = [1, 2, 3]
# array2 = [2, 3, 4]
# array3 = [3, 4, 5]

# common = set(array1) & set(array2) & set(array3)
# print(sorted(common))  # [3]

#---------------------------

A = [1, 2, 3]
B = [2, 3, 4]
C = [3, 4, 5]

for i in A: 
    if i in B and i in C:
        print(i)