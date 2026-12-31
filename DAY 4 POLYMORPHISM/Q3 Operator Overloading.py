#Operator Overloading
#Operator Overloading internally implemented by using magic method
class Deposit:
    def __init__(self,cash):
        self.cash = cash
d1=Deposit(1000)# d1 will create seperate memory
d2=Deposit(2000)# d2 will create seperate memory
print(d1+d2)