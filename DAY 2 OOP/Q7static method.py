class Student:
    #by using class name we can asscess static method
    @staticmethod #decorator
    def get_personal_detail(firstname,lastname):
        print("your personal details=", firstname,lastname)

    @staticmethod
    def contact_detail(mobile_no,rollno):
        print("your contact details=", mobile_no,rollno)

Student.get_personal_detail("Ayush","Ingole")
Student.contact_detail(2121212121,49)
