
class Student:

    def __init__(self,fullname):
        self.name = fullname            #self.name is instance veriable
        print("In Constructor")

s1 = Student("Makarand")
print(s1.name)
