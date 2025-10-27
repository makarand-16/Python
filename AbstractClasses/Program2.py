
class Parent:

    def marry(self):
        print("Deepika")

class Child(Parent):

    def marry(self):
        print("Alia")

obj = Parent()
obj.marry()

obj1 = Child()
obj1.marry()
