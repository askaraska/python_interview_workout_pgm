s = input("enter a string: ")
low = 0
high = len(s) - 1 # ex: madam length is 5: 5 -1 = 4

while low < high: # 0 < 4, 1 < 3,2<2 - false
     if s[low] != s[high]: # 0 != 4(true),
        print("no")
        break
     low = low + 1 # increase the low val
     high = high - 1 # decrease the high val
else:
        print("yes")

#  another method

s = input("enter a string: ")
# string s with its reverse s[::-1]. If they are equal,
if s == s[::-1]:
    print("Yes")
else:
    print("No")