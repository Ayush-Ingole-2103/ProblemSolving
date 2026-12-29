#object variables also called as instance variables

class New:
    def __init__(self):
        self.a = 10

obj1 = New()
obj2 = New()
obj3 = New()

obj1.a=20
obj2.a=300
print(obj1.a)
print(obj2.a)
print(obj3.a)