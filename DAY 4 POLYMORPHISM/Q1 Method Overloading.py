#In python method overloading is not possible
#if we are trying to declare multiple methods with the same name and different number of arguments
#then python will always consider only the last nuber

class Arithmatic:
    def add(self,a):
        print(a)
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)
obj = Arithmatic()
obj.add(10)
obj.add(10,20)
obj.add(1,2,3)

