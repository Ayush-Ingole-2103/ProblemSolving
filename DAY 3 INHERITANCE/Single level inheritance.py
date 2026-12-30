#Single level inheritance
class College: #Parent Class
    def college_name(self): #Member function of college
        print("Modern College")

class Student(College):# Child class
    def student_info(self):#Member function
        print("Name: Ayush Ingole")
        print("Branch Mechanical")


obj = Student()#Object create child class
obj.college_name()
obj.student_info()