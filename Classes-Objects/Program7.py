# Class and Instance Atrributes


class Student:

    college_name = "ABC College"

    def __init__(self,name,marks):
        self.name = name            #self.name is instance veriable/Instance Atrribute
        self.marks = marks

s1 = Student("Makarand",67)
s2 = Student("Kiran",77)

print(s1.name , s1.marks)
print(s1.college_name)

print(s2.name , s2.marks)
print(s2.college_name)


print(Student.college_name)         #Class veriablr can also call by class name
