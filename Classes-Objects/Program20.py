
class Company:
    compName = "FaceBook"

    def __init__(self):
        print("In constructor")
        self.empId = 12
        self.empName = "Kanha"

    def compInfo(self):
        print(self.compName)

emp1 = Company()
emp2 = Company()

emp1.compInfo()
emp2.compInfo()

emp1.compName = "Meta"             #Create Seperate Copy of CompName in emp1 object

emp1.compInfo()
emp2.compInfo()

Company.compName = "Zeta"

emp1.compInfo()
emp2.compInfo()
