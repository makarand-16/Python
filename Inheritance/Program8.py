class Parent:

    def __init__(self):
        print("In Parent Constructor")


    def parentFunc(self):
        print("In Parent function")


class Child(Parent):
    
    def __init__(self):

        #Parent()
        #super().__init__(self)                     #Inccorrect Way
        
        super().__init__()
        print("In Constructor Child")

    def childFunc(self):
        print("In child Function")

obj1 = Child()
obj1.parentFunc()
obj1.childFunc()


