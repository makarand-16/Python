
class Player:
    teamName = "India"

    def __init__(self,jerNo,pName):
        print("In Constructor")
        self.jerNo = jerNo
        self.pName = pName

    @classmethod
    def playerInfo(cls):
        #print(self.jerNo)
        #print(self.pName)
        print(cls.teamName)

cric1 = Player(18,"Virat")
cric2 = Player(45,"Rohit")

Player.playerInfo() 
