
''' evenList = [num*num for num in range(1,11) if num%2==0]
    print(evenList)
    print(type(evenList)) '''

#Internal Code

evenList = list()

for num in range(1,11):

    if(num%2==0):
        evenList.append(num*num)

print(evenList)
print(type(evenList))

