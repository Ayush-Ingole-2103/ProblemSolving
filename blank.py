# # find all duplicates in a list::Q...Write a function to find all the elements tht appear more than once in a list.
# #logic: Use a loop and a dictionary to count occurances.
# #sample input:[4,3,2,7,8,2,1,5,5]
# #expected output:[2,5]

# # arr = [4,3,2,7,8,2,1,5,5]
# # found=[]
# # dup=[]
# # for i in arr:
# #     if i in arr:
# #         if i not in found:
# #             found.append(i)
# #         else:
# #             dup.append(i)

# # print(dup)

# # --------------------------------------------------------------------------------------------------------

# # class add:
# #     num1 = int(input("Enter Num 1 : "))
# #     num2 = int(input("Enter Num 2 : "))
    


# # class add:
# #     num1 = int(input("Enter Num 1 : "))
# #     num2 = int(input("Enter Num 2 : "))
    




# # class Result(add,add):
# #     def total(self):
# #         def add(self):
# #         result=num1 + num2
# #         print (result)


# # obj = Result()
# # obj.total()

# # # --------------------------------------------------------------------------------------------------------
# # QQQQQ
# # def sum_of_adjacent_distances(arr: list[int]) -> int:
# #     if len(arr) < 2:
# #         return 0

# #     total_distance = 0
# #     for i in range(1, len(arr)):
# #         total_distance += abs(arr[i] - arr[i - 1])
# #     return total_distance


# # if __name__ == "__main__":
# #     arr = [10, 11, 7, 12, 14]
# #     print(sum_of_adjacent_distances(arr))  # 12

# # --------------------------------------------------------------------------------------------------------

# # QQQQQ
# # def sum_of_adjacent_distances(arr):
# #     return sum(abs(a - b) for a, b in zip(arr, arr[1:]))

# # arr = [10, 11, 7, 12, 14]
# # print(sum_of_adjacent_distances(arr))  # 12


# # QQQQQ
# n = int(input("Enter the value of N:"))
# arr = []
# for i in range(n):
#     var = int(input())
#     arr.append(var)
# print(arr)

# total_sum = 0
# for i in range(1, len(arr)):
#     total_sum += abs(arr[i] - arr[i - 1])

# print(total_sum)
# # --------------------------------------------------------------------------------------------------------

# # sort dictionary by key or value 
# # Question: write a function to sort dictionary by keys or values in ascending or descending order
# # Logic: use the sorted() function with a custom key or use list comprehension
# # Sample input {"C":3, "B":2,"A":1}


# #CODE1:
# def sort_dict(d, by="key", descending=False):
#     # Index 0 selects the key; index 1 selects the value
#     index = 0 if by == "key" else 1
    
#     sorted_items = sorted(
#         d.items(), 
#         key=lambda item: item[index], 
#         reverse=descending
#     )
#     return dict(sorted_items)

# # Example Usage
# sample = {"C": 3, "B": 2, "A": 1}

# print("By key (asc):", sort_dict(sample, by="key", descending=False))
# # Output: {'A': 1, 'B': 2, 'C': 3}

# print("By key (desc):", sort_dict(sample, by="key", descending=True))
# # Output: {'C': 3, 'B': 2, 'A': 1}

# print("By value (asc):", sort_dict(sample, by="value", descending=False))
# # Output: {'A': 1, 'B': 2, 'C': 3}

# print("By value (desc):", sort_dict(sample, by="value", descending=True))
# # Output: {'C': 3, 'B': 2, 'A': 1}




# #CODE2:
# sample = {"C": 3, "B": 2, "A": 1}

# # Sort by key
# by_key_asc  = dict(sorted(sample.items()))
# by_key_desc = dict(sorted(sample.items(), reverse=True))

# # Sort by value
# by_val_asc  = dict(sorted(sample.items(), key=lambda x: x[1]))
# by_val_desc = dict(sorted(sample.items(), key=lambda x: x[1], reverse=True))

# # --------------------------------------------------------------------------------------------------------
# Remove all elements from a dictionary
# dict = {"A":3,"B":2,"C":3}
# dict.clear()
# print(dict)
#==--------------------------------------------------------------------------------------------------------
#REVERSE A DICTIONARY:
# dict = {"A":1,"B":2,"C":3}
# reversed_dict = {v: k for k, v in dict.items()}
# print(reversed_dict)
#Find Common Key-Value Pairs in two Dictionaries:
# dict1 = {"A":1,"B":2,"C":3}
# dict2 = {"A":2,"B":2,"D":5}
# common_items = {k: dict1[k] for k in dict1 if k in dict2 and dict1[k] == dict2[k]}
# print(common_items)
#----------------------------------------------------------------------------------------------------------

# Read first line: num (N), start, and end
first_line = input().split()
num = int(first_line[0])
start = int(first_line[1])
end = int(first_line[2])

second_line = input().split()
distances = []
for i in range(num):
    distances.append(int(second_line[i]))
