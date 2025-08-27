
# else - suite

#Program 1:

playerList = ["Rohit","Shubman","Virat","Ayyar","KLRahul"]

playerName = input("Enter player name: ")

for player in playerList:

    if(player==playerName):
        print(player,"is present")
        break

else:
    print(playerName,"is not present")
