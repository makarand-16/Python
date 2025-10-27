
class Demo:

    def fun(self):
        print("In Demo fun")

class Memo:

    def fun(self):
        print("In memo fun")

def callFun(obj):
    
    if hasattr(obj,'fun'):
        obj.fun()
    
    elif hasattr(obj,'gun'):
        obj.gun()


obj1 = Demo()
obj2 = Memo()

callFun(obj2)
