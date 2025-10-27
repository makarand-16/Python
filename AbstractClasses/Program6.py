
from abc import ABCMeta,abstractmethod

class Hyundaii(metaclass = ABCMeta):

    def slogan(self):
        print("New thinking,New Possibilities")

    #@abstractmethod
    def carType(self):
        pass

class Verna(Hyundaii):

    def carType(self):
        print("sedan")

class Creta(Hyundaii):

    def carType(self):
        print("SUV")


obj = Verna()
obj.slogan()
obj.carType()

obj1 = Creta()
obj1.slogan()
obj1.carType()

