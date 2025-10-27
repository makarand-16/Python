
def decorFun(func):
    
    def wrapper():
        print("start wrapper")
        func()
        print("End wrapper")

    return wrapper

def normalFun():
    print("Hello in normal fun")


normalFun = decorFun(normalFun)

normalFun()
