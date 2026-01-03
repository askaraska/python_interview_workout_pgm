a = [2,4,8,3]
mul = 1
for i in a:
   mul *= i
print(mul)

import math
a = [2,4,8,3]
res = math.prod(a)
print(res)

from functools import reduce
from operator import mul

a = [2,4,8,3]
res = reduce(mul,a)
print(res)
