A = [1,1,0,1,1,1,0,1,1,1,1]
p= 0 #maximum length of consecutive 1's
q= 0 #minimum length of consecutive 1's
for i in A: # i= element in array A
    if i == 1:
        q += 1 # increment the count of consecutive 1's
        p = max(p, q) # update the maximum length if necessary
    else:
        q = 0 # reset the count of consecutive 1's

print(p)