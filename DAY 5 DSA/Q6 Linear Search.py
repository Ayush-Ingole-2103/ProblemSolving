#create function with two parameter feature which are an array and a value
#look through the array and check if the current element matches the value
#if it is return the index at which the element is found
#

def linear_search(arr,value):
    for i in range(len(arr)):
        if arr[i]==value:
            print("Element found at index:",i)
            return i
    print("Element not found")
    return -1

array=[1,2,3,4,5,6,7,8,9]#start exeecution
target=10
linear_search(array,target)#calling function

