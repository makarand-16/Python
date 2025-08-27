

                                                   # Sequence Type


# 1.String

# Three Ways to write the String:

# 1st Way-

friend1 = "Makarand"
print(friend1)
print(type(friend1))

# 2nd Way-

friend2 = 'Kiran'                        # Standard Way to write String
print(friend2)
print(type(friend2))

# 3rd way-

friend3 = '''Rahul'''
friend4 = """Aashish"""
print(friend3)
print(type(friend3))
print(friend4)
print(type(friend4))


# 2.List

empList = [11,"Makarand",20.5,20,"Kiran",12.5]
print(empList)
print(type(empList))

empList[4] = "Ashish"               # Data can be change in List i.e List is Mutable
print(empList)


# 3.Tuple

empTuple = (11,"Makarand",12.5,19,"Kiran",34.7)
print(empTuple)
print(type(empTuple))

#empTuple[4] = "Ashish"              # Data can't be change on Tuple
#print(empTuple)


# 4.Range

x = range(51)                        # It consider range (0,51)
print(x)
print(type(x))

y = range(21,31)

for i in y:
    print(i)




