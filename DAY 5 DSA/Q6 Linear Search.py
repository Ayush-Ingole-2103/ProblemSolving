#create function with two parameter feature which are an array and a value
#look through the array and check if the current element matches the value
#if it is return the index at which the element is found
#

def linear_search(arr,value): #---------->O(1)
    for i in range(len(arr)): #---------->O(n)
        if arr[i]==value: #----------->O(1)
            print("Element found at index:",i) #----------->O(1)
            return i #------------>O(1)
    print("Element not found") #------------>O(1)
    return -1

array=[1,2,3,4,5,6,7,8,9]#start exeecution#----------->O(1)
target=7#----------->O(1)
linear_search(array,target)#calling function #------------>O(1)

#TOTAL TIME COMPLEXITY= O(1) + O(n)= O(n)

