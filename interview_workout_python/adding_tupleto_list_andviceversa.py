a = [1,2,3]
b = (4,5)
c = [6,7]
# add tuple to list a
a.extend(b)
print(a)
# by convert c_list to tuple datatype and add_c to b_tuple
d = b + tuple(c)
print(d)