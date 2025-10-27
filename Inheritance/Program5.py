class Parent:

    def __init__(self):
        print("In Constructor")


    def parentFunc(self):
        print("In Parent function")


class Child(Parent):
    pass

obj1 = Child()
obj1.parentFunc()


