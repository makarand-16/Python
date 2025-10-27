
#Array Functions

import array as arr

data = arr.array('i',[10,20,30,40,50])
print(data)

data.append(60)
print(data)

print(data.buffer_info())

print(data.count(30))

data.extend([70,80])
print(data)

print(data.index(50))

data.insert(4,500)
print(data)

data.pop()
print(data)

data.remove(500)
print(data)

data.reverse()
print(data)


