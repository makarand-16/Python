
class Employee:

    #Class veriables
    compName = "FaceBook"

    def __init__(self,empId=0,empName=None):
        print("In constructor")

        #Instance Veriables
        self.empId = empId
        self.empName = empName

    #Instance Method
    def empInfo(self):
        print(self.empId)
        print(self.empName)

emp1 = Employee(12,"Makarand")
emp2 = Employee(13,"Kiran")
emp3 = Employee()

emp1.empInfo()
emp2.empInfo()
emp3.empInfo()
