
class Company:

    x = 10
    def __init__(self,compName,loc):
        print("In Constructor")
        self.compName = compName
        self.loc = loc

    def compInfo(self):
        print(self.compName)
        print(self.loc)


class Employee(Company):
    pass

obj1 = Company("Microsoft","Pune")
obj2 = Company("Microsoft","Banglore")

obj1.compInfo()

