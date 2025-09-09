#Set Methods

#8.isdisjoint()

setData1 = {1,2,3,4}
setData2 = {7,8,5,6}

print(setData1)
print(setData2)
print(setData1.isdisjoint(setData2))

#9.issuset()

setData3 = {1,2,3,4}
setData4 = {3,4,5,6}

print(setData3.issubset(setData4))

setData5 = {3,4,5,6,2,1}

print(setData3.issubset(setData5))

#10.issuperset()

setData6 = {1,2,3,4}
setData7 = {3,4,5,6}

print(setData6.issuperset(setData7))

setData8 = {3,4,5,6,2,1}

print(setData8.issuperset(setData7))



