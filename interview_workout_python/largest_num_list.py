a = [8,3,5,1,9,12]

res = max(a)
print(res)


a = [8,3,5,1,9,12]
res = a[0]
for val in a:
   if val > res:
      res = val
print(res)



a = [8,3,5,1,9,12]
a.sort()
res = a[-1]
print(res)

from functools import reduce
a = [8,3,5,1,9,12]
res = reduce(lambda x,y: x if x > y else y,a)
print(res)