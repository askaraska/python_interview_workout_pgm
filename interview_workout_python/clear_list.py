a = [1,2,3,4,5]
a.clear()
print(a)

a = [1,2,3,4,5]
a = []
print(a)

a = [1,2,3,4,5]
del a[:]
print(a)

while a:
    a.pop()
print(a)