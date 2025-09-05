
''' oddList = [num*num for num in range(1,11) if num%2==1]
    print(oddList)
    print(type(oddList)) '''

#Internal Code

oddList = list()

for num in range(1,11):

    if(num%2==1):
        oddList.append(num*num)

print(oddList)
print(type(oddList))

