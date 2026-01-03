import heapq
tup = (0,1,2,5,3)
k = 2
s_ele = heapq.nsmallest(k,tup)
l_ele = heapq.nlargest(k,tup)
print(s_ele)
print(l_ele)

tup = (0,1,2,5,3)
k = 2
res_sor = sorted(tup)
print(res_sor)
mi = res_sor[:k]
ma = res_sor[-k:]
print(mi)
print(ma)