
from abc import*

class Demo(ABC):

    def __init__(self):
        print("Constructor Demo")

    def fun(self):
        print("In fun method")

    @abstractmethod
    def gun(self):
        pass

obj = Demo()
obj.fun()
