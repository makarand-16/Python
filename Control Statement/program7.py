# Break Statement


# Program 1:

playerList = ["Rohit","Shubman","Virat","Ayyar","KLRahul"]

playerName = input("Enter Player name: ");

flag = 0

for player in playerList:

    if(player==playerName):
        print(player,"is present")
        flag = 1
        break

    
if(flag==0):
    print(playerName,"is not present")



