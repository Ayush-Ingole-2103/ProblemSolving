class Student:
    def __init__(self): #constructor
        self.s_name ="prashant"
        self.s_roll=101. #declaring a instance var inside a constructor

    def getdata(self):
        self.s_mb = 212121212121 #declaring a instance varibale inside a constructor

obj = Student()
obj.getdata()
del obj.s_mb
obj.s_branch="CS" #adding new instance variable using object

print(obj.__dict__)