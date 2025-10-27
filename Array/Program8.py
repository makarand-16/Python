#Array Slicing

import array as arr

arrData = arr.array('i',[10,20,30,40,50])

for i in arrData[::]:
    print(i)


for i in arrData[1:4:-1]:
    print(i)                                #No output


