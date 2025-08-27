

def divByValue(val):

    if(val%4==0 and val%5==0):

        print(val,"is divisible by 4 and 5")
    
    else:
    
        print(val,"is not divisible by 4 and 5")


val = int(input("Enter values: "))
divByValue(val)

