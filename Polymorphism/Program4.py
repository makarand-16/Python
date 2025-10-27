
class Demo:

    def fun(self):
        print("In Demo fun")

class Memo:

    def fun(self):
        print("In memo fun")

def callFun(obj):
    
    if isinstance(obj,Demo):
        obj.fun()
    
    elif isinstance(obj,Memo):
        obj.gun()

    else:
        print("Function not found")


obj1 = Demo()
obj2 = Memo()

callFun(obj1)
