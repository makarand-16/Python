
# Method Overloading

class Demo:

    def add(self,a,b):
        return a+b+c

    def add(self,a,b,c):
        return a+b+c

d = Demo()
print(d.add(10,20))
print(d.add(10,20,30))                         #Error:Python dosen't support method overloading

#But we can acheived ths kind of functionality (method overloading) using another approches.

'''class Demo:

    def add(self,a,b,c=0):
        return a+b+c

d = Demo()
print(d.add(10,20))
print(d.add(10,20,30))'''               

'''class Demo:

    def add(self,*args):
        
        total = 0
        for i in args:
            total += i

        return total

d = Demo()
print(d.add(10,20))
print(d.add(10,20,30))'''
