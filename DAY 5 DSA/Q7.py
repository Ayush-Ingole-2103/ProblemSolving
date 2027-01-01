# # Read first line: num (N), start, and end
# first_line = input().split()
# num = int(first_line[0])
# start = int(first_line[1])
# end = int(first_line[2])

# # Read second line: N space-separated distances
# second_line = input().split()
# distances = []
# for i in range(num):
#     distances.append(int(second_line[i]))

# # Find distances within the given range [start, end]
# result = []
# for i in range(num):
#     d = distances[i]
#     # Use abs(d) to check distance regardless of left (-) or right (+) side
#     if abs(d) >= start and abs(d) <= end:
#         result.append(str(d))

# # Print output
# if len(result) > 0:
#     print(" ".join(result))
# else:
#     print(-1)
# How it works:
# 1. Input Parsing: Reads num, start, and end from the first line, and stores the N employee distances in a list called distances. 
# 2. Range Check: Loops through each distance d. Since negative signs only indicate the left side of the company, abs(d) checks whether the actual distance lies between start and end (inclusive). (If your test cases treat negative values literally rather than by magnitude, replace abs(d) with d.) 
# 3. Output: If at least one employee is in range, prints their distances separated by spaces; otherwise, prints -
#===================================================
#input: 6 30 50
# 29 38. 12 48 39 55
#Output: 38 48 39
# num = 6
# start = 30
# end = 50
# distances = [29, 38, 12, 48, 39, 55]

# # Find distances within the range [start, end]
# result = []
# for i in range(num):
#     d = distances[i]
#     if abs(d) >= start and abs(d) <= end:
#         result.append(str(d))

# # Print output
# if len(result) > 0:
#     print(" ".join(result))
# else:
#     print(-1)

#=========================================================================================

#CHECK

# x,y,z = map(int,input().split())#x=6 , y=30, z=50
# mylist=[]
# for i in range(x):
#     a = int(input())
#     mylist.append(a)

# for j in mylist:
#     if j>=y and j<=z:
#         print(j,end=" ")
