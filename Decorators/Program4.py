#Decorator - Main Code

def decoreFun(func):

    def wrapper():
        print("Good Morning")
        func()
        print("Thanks For using this function")

    return wrapper

@decoreFun
def normalFun():
    print("Hello in normal func")

#decoreFun(normalFun)

normalFun()
