class College:
    collegename = "Modern College" #static variable (1 memory)
    def __init__(self):
        self.studentname = "prashant" #instance variable(3 seprate memory)


principal = College() #Object creation
teacher = College()
accountant = College()
print()
print("principal=", principal.collegename, "...",principal.studentname)
print("teacher=", teacher.collegename, "...",teacher.studentname)
print("accountant=", accountant.collegename, "...",accountant.studentname)

College.collegename = "HBD" #second way to add static variable
principal.studentname="Ayush"
accountant.studentname="ABKLOPIJ"
print()
print("principal=", principal.collegename, "...",principal.studentname)
print("teacher=", teacher.collegename, "...",teacher.studentname)
print("accountant=", accountant.collegename, "...",accountant.studentname)
