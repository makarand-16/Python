
class Demo:

    x = 10

class Memo:

    x = 20

obj1 = Demo()

obj2 = Memo()

print(obj1==obj2)

obj3 = Demo()

obj4 = Demo()

print(obj3==obj4)

obj5 = Demo()

obj6 = obj5

print(obj5==obj6)
