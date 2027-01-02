class Rbi:
    #Declaring Public method
    def publicPolicy(self):
        print("Check the public policy of RBI")
    #declaring private method
    def _privatePolicy(self):
        print("There is Some private policy which is not accessible for Public")
class Sbi(Rbi):
    def __init__(self):#first sbi const called 
        Rbi.__init__(self)#second parent class constr called
    def callingPublicMethod(self): #child class public method
        print('\nInside child class')
        self.publicPolicy() #calling parent class public method)
    def callingPrivateMethod(self):
        self._privatePolicy()#calling parent class Private method
obj1=Sbi()
# obj1.callingPublicMethod()
# obj1.callingPrivateMethod()
obj1.publicPolicy()
obj1._privatePolicy()
# obj2=Rbi()
# obj2.publicPolicy()
# obj2._privatePolicy()