
from abc import ABC,abstractmethod

class FamilyMember(ABC):

    @abstractmethod
    def marriagePreparations(self):
        pass

class Son(FamilyMember):

    def marriagePreparations(self):
        print("Son is arranging the venue,inviting guests,and planning the ceremony")

class Daughter(FamilyMember):
    
    def marriagePreparations(self):
        print("Daughter is arranging the venue,inviting guests,and planning the ceremony")

son = Son()

daughter = Daughter()

son.marriagePreparations()

daughter.marriagePreparations()
    
