# Print Elements that are divisible by 5


import array as arr

arrName = arr.array('i',[])

arrSize = int(input("Enter array size:"))

print("Array Elements:")
for i in range(arrSize):
    value = int(input())
    arrName.append(value)

for value in arrName:
    if value % 5 == 0:
        print(value)
