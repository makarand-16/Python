class Parent:

    def __init__(self):
        print("Parent Constructor1")

    def __init__(self):
        print("Parent Constructor2")

    def printData(self):
        print("In fun1")

    def printData(self):
        print("In fun2")


obj1 = Parent()
obj1.printData()
