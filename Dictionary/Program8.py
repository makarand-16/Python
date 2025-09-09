
# Dictionary Methods

# 8.copy

player = {45:"Rohit",18:"Virat",7:"MSD"}

newData = player.copy()
print(newData)
print(player)

# 9.update()

newDict = {1:"KLRahul"}
player.update(newDict)
print(player)
print(newData)

# 10.setdefault()

val1 = player.setdefault(18,"Kohli")
print(player)
print(val1)

val2 = player.setdefault(19,"Kohli")
print(player)
print(val2)

# 11.fromkey()

lang = {"Java","Pyhton","CPP"}

teacher = "Shashi"

print(player.fromkeys(lang,teacher))

