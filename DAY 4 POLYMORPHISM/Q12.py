from abc import ABC, abstractmethod
class Irctc(ABC):# abstract class

    @abstractmethod

    def bookTicket(self): # abstract mothod
        pass

class MakeMyTrip(Irctc):
    def bookTicket(self):
        print("==============================================")
        print("   Welcome To makemytrip.com   ")
        self.source = input("Enter a source station name")
        self.destination = input("Enter Destination Name")
        self.date = input ("Enter Date")
        print("==============================================")
class GoIbibo(Irctc):
    def bookTicket(self):
        print(" Welcome to GOIBIBO")
class Yatra(Irctc):
    def bookTicket(self):
        print(" Welcome to Yatra.com")

m = MakeMyTrip()
m.bookTicket()
g = GoIbibo()
g.bookTicket()
y = Yatra()
y.bookTicket()