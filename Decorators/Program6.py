def decoreFun(func):

    print("In decore fun")

    def wrapper(*args):
        print("start wrapper")
        val = func(*args)
        ret val
        print("End wrapper")

    return wrapper

@decoreFun
def normalFun(x,y):

    print("In normal fun")
    return x+y

#normalFun = decoreFun(normalFun)

print(normalFun(10,20))
