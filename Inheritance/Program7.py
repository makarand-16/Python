class Parent:

    def __init__(self):
        print("In Constructor")


    def parentFunc(self):
        print("In Parent function")


class Child(Parent):
    
    def __init__(self):
        print("In Constructor Child")

    def childFunc(self):
        print("In child Function")

obj1 = Child()
obj1.parentFunc()
obj1.childFunc()


