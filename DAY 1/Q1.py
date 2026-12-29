#list1 = [1, 2, 2,1]
#list2 = [2,2]

#common = [item for item in list1 if item in list2]
#print(common) 
#-------------

A=[1,2,2,1] #-----------------> 0(1)
B=[2,2] #-----------------> 0(1)
c=[] #-----------------> 0(1)
for i in B: #i=1 #-----------------> 0(n)
    if i in A and i not in c: #-----------------> 0(1)
        c.append(i) #-----------------> 0(1)
    print(c) #-----------------> 0(1)

#TOTAL TIME COMPLEXITY  o(1)+o(n)=o(n)

#---------------