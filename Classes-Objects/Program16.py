
class Employee:

    def __init__(self):
        print("In Constructor")
        self.x = 10
        self.x = 20                         # Second x overwrites the first one

        def disp(self):
            print(self.x)
            print(self.y)

obj = Employee()
