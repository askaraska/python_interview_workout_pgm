a = [-10,15,0,20,-5,30,-2]

for i in a:
   if i < 0:
       print(i)


res = [val for val in a if val < 0]
print(res)


res = filter(lambda x: x < 0,a)
print(list(res))
