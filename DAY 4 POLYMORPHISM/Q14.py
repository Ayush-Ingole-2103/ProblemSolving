#write a programme to accept student name. and marks from the keyboard.
#  and create a dictionary.
#  also display student marks by taking student name as input

n = int(input("Enter the number of students: "))
d={}
for i in range(n):
    name=input("Enter Student Name: ")
    marks=input("Enter Student Marks: ")
    d[name]=marks
while True:
    name=input("Enter Student Name to get Marks: ")
    marks=d.get(name,-1)
    if marks== -1:
        print("Student Not Found")
    else:
        print("The marks of",name,"are",marks)
    option=input("DO YOU WANT TO FIND ANOTHER STUDENTS MARKS [YES|NO]").lower()
    if option == "no":
        break
print("Thanks for using our application")