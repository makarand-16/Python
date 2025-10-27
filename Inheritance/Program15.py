# Protected

class Student:

    def __init__(self):
        self.name = "Harry"

    def _fullName(self):            #Protected Method
        return "Makarand"

class Subject(Student):
    pass

obj1 = Student()
obj2 = Student()

print(obj1.name)
print(obj2._fullName())
