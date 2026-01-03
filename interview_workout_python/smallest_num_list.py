a = [8,3,5,1,9,12]

res = min(a)
print(res)


a = [8,3,5,1,9,12]
res = a[0]
for val in a:
   if val < res:
      res = val
print(res)


a = [8,3,5,1,9,12]
a.sort()
res = a[0]
print(res)
