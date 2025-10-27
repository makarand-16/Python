
#Private
class Employee:

    def __init__(self):
        self.__name = "Makarand"


obj = Employee()
# print(obj.name)                           #Not access outside class

print(obj._Employee__name)                  #Private veriable Access indeirectly

print(dir(obj))
