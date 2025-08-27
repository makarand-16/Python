

def sumNum(a):

    sum = 0
        
    for i in range(1,a+1):
        sum = sum + i

    print(sum)
         
a = int(input("Enter value for a: "))

sumNum(a)
