
#List Methods

'''Deletion'''

#remove()

player = ["Rohit","SKY","Virat","SKY"]
print(player)
player.remove("SKY")
print(player)

#pop()    - Remove and Return item at index (default last).

player1 = ["Rohit","SKY","Virat","Shreyash"]
print(player1)
player1.pop()
print(player1)

#clear()

player2 = ["Rohit","SKY","Virat","Shreyash"]
print(player2)
player2.clear()
print(player2)

#count   - Return number of ocuurences of value

player3 = ["Rohit","SKY","Virat","Shreyash"]
print(player3)
print(player3.count("Virat"))
