#Set Methods

#1.add()

setData = {1,2,3,4}
print(setData)
setData.add(5)
print(setData)

#2.copy()

setData1 = {1,2,3,4,5}
setData2 = setData1.copy()
print(setData1)
print(setData2)

#3.difference()

setData3 = {1,2,3,4}
setData4 = {3,4,5,6}
setData5 = setData3.difference(setData4)
print(setData3)
print(setData4)
print(setData5)

#4.difference_update()

setData6 = {1,2,3,4}
setData7 = {3,4,5,6}
setData6.difference_update(setData7)
print(setData6)
print(setData7)

