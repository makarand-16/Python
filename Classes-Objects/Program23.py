
class Player:
    teamName = "India"

    def __init__(self,jerNo,pName):
        print("In Constructor")
        self.jerNo = jerNo
        self.pName = pName

    def playerInfo(self):
        print(self.jerNo)
        print(self.pName)
        print(self.teamName)

cric1 = Player(18,"Virat")
cric2 = Player(45,"Rohit")

Player.playerInfo()                     #Error

''' Class Method associated with class rather than the instnce.
    Defining using @classmethod decorater and takes cls as parameter,referring to class itself.
    Can access and modify class level attributes.  '''
