from abc import ABC, abstractmethod
class Help4code(ABC): # abstract class
    @abstractmethod #decorator
    def training(self): #abstract method
        pass

    @abstractmethod  #abstract method 2
    def placement(self):
        pass

class Ashish(Help4code): #SLH
    def training(self):
        print('C , C++, Java')
    def placement(self):
        print("Java Placement")

class Ankush(Help4code): #SLH
    def training(self):
        print('Python | Django')
    def placement(self):
        print("Python Placement")

class Prashant(Help4code): #SLH
    def training(self):
        print('Machine Learning')
    def placement(self):
        print("Data Science Placement")

class Ayush(Help4code): #SLH
    def training(self):
        print('Prompting and RAG')
    def placement(self):
        print("AI Placement")

obj1 = Ashish()
obj1.training()
obj1.placement()

obj1 = Ankush()
obj1.training()
obj1.placement()

obj1 = Prashant()
obj1.training()
obj1.placement()

obj1 = Ayush()
obj1.training()
obj1.placement()

