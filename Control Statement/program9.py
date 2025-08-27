# Nested for loop

'''
# Program 1:

x = int(input("Enter value for x: "))

for i in range(x):
    print("*",end=" ")

print()        '''

'''
# Program 2:

x = int(input("Enter value for x: "))

for i in range(1,x+1):
    print(i,end=" ")

print()                '''

'''
# Program 3:

x = 15

for i in range(2,x+1,2):
    print(i,end=" ")

print()         '''

'''
# Program 4:

x = 10

for i in range(1,x+1):
    
    if(i%2==0):
        print("*",end=" ")
    else:
        print(i,end=" ")

print()                        '''

# Program 5

x = 50

for i in range(1,x+1):

    if(i%5==0 and i%2==1):
        print(i,end=" ")
    elif(i%5==0):
        print("*",end=" ")

print()
