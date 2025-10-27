
from abc import ABCMeta,abstractmethod

class Hyundaii(metaclass = ABCMeta):

    def slogan(self):
        print("New thinking,New Possibilities")

    @abstractmethod
    def carType(self):
        pass

obj = Hyundaii()

