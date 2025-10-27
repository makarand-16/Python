
from abc import*

class Hyndaii(ABC):

    def slogan(self):
        print("Slogan")

    @abstractmethod
    def carType(self):
        pass

class Suv(Hyndaii):

    def carType(self):
        print("Suv Type")

class Sedan(Hyndaii):

    def carType(self):
        print("Sedan Type")

print(type(ABC))
