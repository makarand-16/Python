#Product of Even Elements

import array as arr

arrName = arr.array('i',[])

arrSize = int(input("Enter array size:"))

prod = 1

print("Array Elements:")
for i in range(arrSize):
    value = int(input())
    arrName.append(value)
    if(arrName[i]%2==0):
        prod = prod*arrName[i]

print("Product of even elements:",prod)

