s = "hello world"
res = s.replace("l", "")
print(res)

# filter method
s = "hello world"
r = ''.join(filter(lambda x: x !="o",s))
print(r)

# regular expression
import re
s = "hello world"
f = re.sub("[aeiou]","",s)
print(f)
