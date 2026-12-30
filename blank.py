# find all duplicates in a list::Q...Write a function to find all the elements tht appear more than once in a list.
#logic: Use a loop and a dictionary to count occurances.
#sample input:[4,3,2,7,8,2,1,5,5]
#expected output:[2,5]

# arr = [4,3,2,7,8,2,1,5,5]
# found=[]
# dup=[]
# for i in arr:
#     if i in arr:
#         if i not in found:
#             found.append(i)
#         else:
#             dup.append(i)

# print(dup)

# --------------------------------------------------------------------------------------------------------

# class add:
#     num1 = int(input("Enter Num 1 : "))
#     num2 = int(input("Enter Num 2 : "))
    


# class add:
#     num1 = int(input("Enter Num 1 : "))
#     num2 = int(input("Enter Num 2 : "))
    




# class Result(add,add):
#     def total(self):
#         def add(self):
#         result=num1 + num2
#         print (result)


# obj = Result()
# obj.total()

# # --------------------------------------------------------------------------------------------------------
# QQQQQ
# def sum_of_adjacent_distances(arr: list[int]) -> int:
#     if len(arr) < 2:
#         return 0

#     total_distance = 0
#     for i in range(1, len(arr)):
#         total_distance += abs(arr[i] - arr[i - 1])
#     return total_distance


# if __name__ == "__main__":
#     arr = [10, 11, 7, 12, 14]
#     print(sum_of_adjacent_distances(arr))  # 12

# --------------------------------------------------------------------------------------------------------

# QQQQQ
# def sum_of_adjacent_distances(arr):
#     return sum(abs(a - b) for a, b in zip(arr, arr[1:]))

# arr = [10, 11, 7, 12, 14]
# print(sum_of_adjacent_distances(arr))  # 12


# QQQQQ
n = int(input("Enter the value of N:"))
arr = []
for i in range(n):
    var = int(input())
    arr.append(var)
print(arr)

total_sum = 0
for i in range(1, len(arr)):
    total_sum += abs(arr[i] - arr[i - 1])

print(total_sum)