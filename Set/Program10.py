#Set Methods

#5.disacard()

setData = {1,2,3,4,5}
setData.discard(10)
print(setData)

#6.intersection()

setData1 = {1,2,3,4}
setData2 = {3,4,5,6}
setData3 = setData1.intersection(setData2)
print(setData1)
print(setData2)
print(setData3)

#7.intersection_update()

setData4 = {1,2,3,4}
setData5 = {3,4,5,6}
print(setData5)

setData6 = setData4.intersection_update(setData5)

print(setData4)
print(setData5)
print(setData6)
