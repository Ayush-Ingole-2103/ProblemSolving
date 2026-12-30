# def find_second_largest(arr):
#     # Need at least 2 elements to find the second largest
#     if len(arr) < 2:
#         return None

#     largest = float('-inf')
#     second_largest = float('-inf')

    
#     for num in arr: # Iterate through the array
#         if num > largest:
#             second_largest = largest
#             largest = num
#         elif num > second_largest and num != largest:
#             second_largest = num

#     # If all elements were identical, second_largest remains -inf
#     if second_largest == float('-inf'):
#         return None

#     return second_largest

# # Sample Input
# arr = [7, 3, 9, 2, 8]
# second = find_second_largest(arr)
# print(f"Second Largest: {second}")


mylist = [7, 3, 9, 2, 8]
mylist.sort()
print(mylist)
print(mylist[-2])