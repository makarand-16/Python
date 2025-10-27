
class Parent:

    def property(self):
        print("Car,FLat,Gold")

    def career(self):
        print("Engg")

    @abstractmethod
    def marry(self):
        pass

class Child(Parent):
    
    def career(self):
        print("Youtuber")


obj1 = Child()

obj1.property()
obj1.career()
