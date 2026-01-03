a = -5
b = 3

for i in range(a,b+1):
    if i > 0:
        print(i,end = " ")


while a <= b:
    if a > 0:
        print(a,end = " ")
    a += 1


s = -3
e = 5
res = [i for i in range(s,e+1) if i > 0]
print(res)

s = -3
e = 5
res = filter(lambda x: x > 0, range(s,e+1))
print(list(res))
