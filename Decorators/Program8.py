#Decorator Chaning

def decoreFun(func):

    def wrapper():
        print("Start wrapper2")
        func()
        print("End wrapper2")

    return wrapper

def decoreRun(func):

    def wrapper():
        print("Start wrapper1")
        func()
        print("End wrapper1")

    return wrapper

@decoreFun
@decoreRun
def normalFun():
    print("In normal fun")

#normalFun = decoreFun(decorRun(normalFun))

normalFun()
