
import array as arr

arrData = arr.array('i',[10,20,30,40,50])

for i in arrData[4:6:1]:
    print(i)                        #50

print(arrData[4])                   #50
print(arrData[5])                   #error
