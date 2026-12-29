class New:
    a = 10
    def __init__(self):
        self.name="Ayush"


obj1 = New()
obj2 = New()
obj3 = New()
New.a = 40

print(obj1.a)
print(New.a)