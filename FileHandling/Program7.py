
f1 = open("Core2web.txt","rb")
f1.seek(-11,2)
print(f1.read().decode("utf-8"))
f1.seek(-11,1)
print(f1.read().decode("utf-8"))
