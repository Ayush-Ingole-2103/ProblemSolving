#MULTIPLE INHERITANCE
class Subject:
    math =int(input("Enter paper marks of math : "))
    Des = int(input("Enter paper marks of Design Engineering : "))
    clang =int(input("Enter paper marks of C-Language : "))
    english =int(input("Enter paper marks of english : "))



class PracMarks:
    cprac = int(input("Enter Practical marks of c language : "))




class Result(Subject,PracMarks):
    def total(self):
        if self.math >= 40 and self.Des >= 40 and self.clang >= 40 and self.english >= 40 and self.cprac >= 40:
            print("pass")
        else:
            print("fail")


obj = Result()
obj.total()