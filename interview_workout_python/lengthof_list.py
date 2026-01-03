a = [1,2,3,4,5]
print(len(a))

list_length = 0

for i in a:
    list_length += 1

print(list_length)


from operator import length_hint
res = length_hint(a)
print(res)

