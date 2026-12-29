class Hod:
    def __init__(self,name,mobile_no,email_id):
        self.name = name
        self.email = email_id
        self.mobileno = mobile_no

    def show(self):
        print('name = ',self.name)
        print('age = ',self.email)
        print('rollno = ',self.mobileno)

obj = Hod('Ayush', 2121212121 , "xyz@gmail.com")
obj.show()
        