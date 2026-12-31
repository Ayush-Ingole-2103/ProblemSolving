# [[100,198,333,323],
#  [122,232,221,111],
#  [223,565,245,764]]

#output:Max element from each of three list
# 333 
# 232 
# 764
data = [[100, 198, 333, 323],
        [122, 232, 221, 111],
        [223, 565, 245, 764]]
print("Max element from each of three list:")
for i in data:
    max = i[0]  
    for num in i:
        if num > max:     
            max = num
    print(max)


