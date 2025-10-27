
def normalFun(**argv):               #Veriable number of positional argument
    
    sumData = 0

    for k,v in argv.items():
        sumData += v

    return sumData

print(normalFun(x=10,y=20,z=30))
