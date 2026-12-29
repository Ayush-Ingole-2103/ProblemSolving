def f(i,values = []):#function definition with default argument
    values.append(i)#adds the value of i to the list values
    print (values)#prints the list values

f(1)#calling function with 1 as argument
f(2)#calling function with 2 as argument
f(3)#calling function with 3 as argument

#A. [1] [2] [3]
#B. [1] [1, 2] [1, 2, 3]
#C. 1 2 3
#D. [1, 2, 3]