
f1 = open("Core2web.txt","r")

f1.seek(11,0)

print(f1.read(10))
print(f1.tell())
print(f1.read(10))
print(f1.tell())

f1.close()

