arr = [12,34,56,78]
res = max(arr)
print(res)

arr = [12,34,56,78]
res = arr[0]

for i in arr:
    if i > res:
	    res = i
print(res)

arr = [12,34,56,78]
res = arr[0]
for i in range(1,len(arr)):
    if arr[i] > res:
        res = arr[i]
print(res)

arr = [12, 34, 56, 78]
arr.sort()
res = arr[-1]
print(res)

from functools import reduce
arr = [12, 34, 56, 78]
res = reduce(max,arr)
print(res)
