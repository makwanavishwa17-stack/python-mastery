a = [10,20]
b = [10,20]

print(a == b)
print(a is b)
print(id(a))
print(id(b))
print(type(a))
print(type(b))

c = a
c.append(30)
print(a)

d = a.copy()
d.append(40)
print(a)