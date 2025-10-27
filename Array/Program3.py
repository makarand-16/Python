
import array as arr

arrName = arr.array('i',[])

size = int(input("Enter the length of the array: "))

print("Enter Values:")

for i in range(size):
    x = int(input())
    arrName.append(x);

print("Array Elements")
for i in arrName:
    print(i)                            # In this for i is element value not index

print("Array Elements & Indexes")
for i in range(len(arrName)):           # In this for i is index 
    print("Element : ",arrName[i]," ","index : ",i)
