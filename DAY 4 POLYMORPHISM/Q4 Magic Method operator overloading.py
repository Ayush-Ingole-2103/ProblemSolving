#Magic method available for every operator to overload any operator
#we have to override that method in our class.the __add__ method is
#a magic method which gets called when we add two numbers
#using the + operator

class Deposit:
    def __init__(self,cash):
        self.cash = cash
    def __add__(self,other): #Magic method
            return self.cash+other.cash
d1=Deposit(1000)# d1 will create seperate memory
d2=Deposit(2000)# d2 will create seperate memory
print("Total cash deposit amount: ",d1+d2)