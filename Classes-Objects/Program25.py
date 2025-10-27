
#Static Method


class Player:
    teamName = "India"

    def __init__(self,jerNo,pName):
        print("In Constructor")
        self.jerNo = jerNo
        self.pName = pName

    @staticmethod
    def playerInfo():
        print(Player.teamName)     #teamName he class veriable ahe, te class chya navane access kel pahije.inthe case of an inst                                    ance method ,using seld or an instance

cric1 = Player(18,"Virat")
cric2 = Player(45,"Rohit")

Player.playerInfo() 
