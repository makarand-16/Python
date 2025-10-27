
class Demo:

    x = 10

    def __eq__(self,obj):
        print("I am here")
        return id(self)==id(obj)

class Memo:

    x = 20

obj1 = Demo()
obj2 = Memo()

print(obj1 == obj2)


