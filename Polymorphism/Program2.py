
class Demo:

    def fun(self):
        print("In Demo fun")

class Memo:

    def fun(self):
        print("In memo fun")

def callFun(obj):

    print(id(obj3))
    
    if id(obj) == id(obj1):
        obj.fun()
    
    elif id(obj) == id(obj2):
        obj.gun()


obj1 = Demo()
obj2 = Memo()

callFun(obj1)

obj3 = Demo()
