'''s = "python is fun"
res = s.split()
print(res)'''

s = "python is fun"
words = s.split()
res = " "

for word in reversed(words):
    res = res + word + " "
res = res.strip()
print(res)

# another method split and join
str = input("enter a string: ")
fin = str.split()[::-1]
print(fin)
final = ' '.join(str.split()[::-1])
print(final)