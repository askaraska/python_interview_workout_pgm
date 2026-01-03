starting = 1
ending = 10
for i in range(starting,ending+1):
    if i % 2 != 0:
        print(i,end=" ")

starting = 1
ending = 10
res = [i for i in range(starting,ending+1) if i % 2 != 0]
print(res)

starting = 1
ending = 10
for i in range(1,ending+1,2):
    print(i,end=" ")
