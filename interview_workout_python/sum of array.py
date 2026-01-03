arr = [12, 34, 56, 78]
print(arr)
result = sum(arr)
print(result)

ar = [12, 34, 56, 78]
total = 0
for i in ar:
    total += i
print(total)

from functools import reduce
arr = [12,34,56,78]
res = reduce(lambda x,y: x + y, arr)
print(res)
