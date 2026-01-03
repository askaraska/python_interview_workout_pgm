num1 = int(input("enter initial number: "))
num2 = int(input("enter final number: "))
prime_no = list()   #empty list creation for putting prime number
for num in range(num1,num2):
    prime = True
    for i in range(2,num):
        if (num % i) == 0:
            prime = False
    if num == 1:
        prime = False
    if prime:
        prime_no.append(num)
print("the prime no in an interval is: ",num1,"and",num2,":",prime_no)
