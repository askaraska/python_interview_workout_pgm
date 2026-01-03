t1 = [(4,5),(4,),(8,6,7),(1,),(3,4,6,7)]
k = 1
res = []
for t in t1:
   if len(t) != k:
      res.append(t)
print(res)
