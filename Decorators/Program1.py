
def Outer():
    print("In Outer")

    def Inner1():
        print("In Inner1")
    
    def Inner2():
        print("In Inner2")

    return Inner1,Inner2


retfun = Outer()

retfun[0]()
retfun[1]()
