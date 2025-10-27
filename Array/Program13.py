
#Print sum of odd elements from array


import array as arr

arrSize = int(input("Enter Array Size:"))

arrName = arr.array('i',[])

sum = 0;

print("Array Elements:")
for i in range(arrSize):
    value = int(input())
    arrName.append(value)
    if(arrName[i]%2==1):
        sum = sum+arrName[i]

print("Sum of all odd elements:",sum)

