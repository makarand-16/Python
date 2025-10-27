
class Student:

    name = "anonymous"

    def __init__(self,name,marks):
        self.name = name            #self.name is instance veriable/Instance Atrribute
        self.marks = marks

s1 = Student("Makarand",67)
s2 = Student("Kiran",77)

print(s1.name)
print(s2.name)

print(Student.name)
