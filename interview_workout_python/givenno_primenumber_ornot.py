# find given number is prime number or not

number = int(input("enter number to find prime number or not: "))
count = 0
for i in range(1,number+1):
    if number % i == 0:
        count = count + 1
if count == 2:
    print("prime number")
else:
    print("not a prime number")
