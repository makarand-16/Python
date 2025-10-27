
class Employee:

    def __new__(cls):
        print("create")
        return object.__new__(cls)
            

    def __init__(self):
        print("Constructor")

Employee()
