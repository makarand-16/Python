

# 5.Identity Operator

lisrdata1 = [10,20,30,40,50]

x = 10
y = 10

print(id(x))
print(id(y))
print(x is y)      # true

a = 10
b = 20

print(id(a))
print(id(b))

print(a is b)        # false
print(a is not b)    # true


# 6.Membership Oprator

listData2 = [10,20,30,40,50]

m = 10
p = 60

print(m in listData2)          # true
print(p not in listData2)      # true
