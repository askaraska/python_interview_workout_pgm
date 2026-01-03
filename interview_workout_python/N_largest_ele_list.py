import heapq

l = [81,52,45,10,3,2,96]
res = heapq.nlargest(2,l)
print(res)

l = [81,52,45,10,3,2,96]
n = 3
res = sorted(l,reverse = True)[:n]
print(res)

l = [81,52,45,10,3,2,96]
n=2
l.sort()
print(l[-n:])

