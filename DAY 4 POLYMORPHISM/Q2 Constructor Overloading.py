#Constructor Overloading
#Constructor Overloading is not possible in python
#If we define multiple constructors then the last constructor will be
#Therefore Error will Occur
class Arithmatic:
    def __init__(self):
        print("There is no arguments")
    def __init__(self,a):
        print("Passing one arguments")
    def __init__(self,a,b):
        print("Passing two arguments")

obj = Arithmatic()
obj = Arithmatic(10)
obj = Arithmatic(2,2)
