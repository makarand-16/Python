# factorial 

def numFact(val):

    fact = 1

    for i in range(1,val+1):

        fact = fact*i

    return fact


val = int(input("Enter value: "))

fact = numFact(val)

print(fact)
