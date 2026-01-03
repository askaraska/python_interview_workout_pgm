a = [10,20,4,45,99]
max1 = max2 = float('-inf')
for num in a:
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2 and num != max1:
        max2 = num
print(max2)

a = [10,20,4,45,99]
a.sort(reverse=True)
res = a[1]
print(res)


import heapq
a = [10,20,4,45,99]
res = heapq.nlargest(3,a)
print(res)
print(res[1])
