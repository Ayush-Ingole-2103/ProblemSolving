mylist=[7,9,-3,8,-6,-7,8,10]
max2=0
large=0
for i in range(0,len(mylist)-1):
    max=mylist[i]
    for j in range(0,len(mylist)):
        max2=max*mylist[j]
        if max2 > large:
            large=max2
print(large)