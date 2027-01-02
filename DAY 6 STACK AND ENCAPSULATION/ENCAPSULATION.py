#CONCEPT OF ENCAPSULATION:
#=========================================================================================================
class Base: #parent class
    def __init__(self):
        print("Parent class constructor called")
        self.a = "Ayush" #Public data member
        self.__c = "Ashish" #Private data member
#Creating Derived class/child class
#=========================================================================================================
class Derived(Base): #child class
    def __init__(self):
        #calling constructor of base class
        Base.__init__(self)
        #print("Calling private member of base class: ")
        print(self.a)
        print(self.__c) 
#=========================================================================================================
# obj1 = Derived()
# print(obj1.a) 
# print(obj1.__c) 
#=========================================================================================================
obj2 = Base()
print(obj2.a)#Accessible
print(obj2.__c) #Not Accessible
#=========================================================================================================