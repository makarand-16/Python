
#Dictionary Methods

# 1.get() : Returns value of key if key is in the dictionary,else default

player = {45:"Rohit",18:"Virat",7:"MSD"}
print(player)
print(player.get(77))

# 2.items()

for key,value in player.items():
    print(key,":",value)

# 3.keys()

print(player.keys())

# 4.values()

print(player.values())

# 5.popitem()

player.popitem()
print(player)

# 6.pop()

print(player.pop(45))
print(player)

# 7.clear()

player.clear()
print(player)
