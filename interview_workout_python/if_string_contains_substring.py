s = "Geeks welcome to the Geek kingdom!"
if "Geek" in s:
    print("substring found")
else:
    print("substring not found")

if "For" in s:
    print("substring found")
else:
    print("substring not found")

import operator as op
s = "Geeks welcome to the Geek kingdom!"
s2 = ("Geek")
if op.contains(s,s2):
    print("substring found")
else:
    print("substring not found")

print(s.index("kingdom"))
