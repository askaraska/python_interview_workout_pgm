a = [1,2,3,4,5,6,7,8,9,10]
for i in a:
    if i % 2 != 0:
         print(i,end = " ")



a = [1,2,3,4,5,6,7,8,9,10]

res = [val for val in a if val % 2 != 0]
print(res)


a = [1,2,3,4,5,6,7,8,9,10]
res = list(filter(lambda val: val % 2 != 0,a))
print(res)
