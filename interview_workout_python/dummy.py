# i = 10
# while i <= 200:
#     print(i, end=" ")
#     i = i + 10

# for i in range(1,3):
#     print("week:",i)
#     for j in range(1,4):
#         print("day:",j)

# i = 10
# while i > 0:
#     print(i, end=" ")
#     i = i - 1

# number = 5
# fact = 1
# while number > 0:
#     fact = fact * number
#     number -= 1
# print(fact)
#
# number = 5
# fact = 1
# for num in range(1,number+1):
#     fact = fact * num
# print(fact)

# import numpy as np
# A = np.array([[1,2,3],[4,5,6],[7,8,9]])
# B = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print("MATRIX A:\n",A)
# print("MATRIX B:\n",B)
# c = np.add(A,B)
# d = np.subtract(A,B)
# print("result of addition of A and B:",c)
# print("result of substraction of A and B:",c)

# matrix1 = [[1,2],[3,4]]
# matrix2 = [[4,5],[6,7]]
# print("matrix1:")
# for row in matrix1:
#     print(row)
# print("matrix2:")
# for row in matrix2:
#     print(row)
# add_result = [[0,0],[0,0]]
# sub_result = [[0,0],[0,0]]
# #perform addition and substraction
# for i in range(len(matrix1)):
#     for j in range(len(matrix1[0])):
#         add_result[i][j] = matrix1[i][j] + matrix2[i][j]
#         sub_result[i][j] = matrix2[i][j] - matrix1[i][j]
# print("add_result:")
# for row in add_result:
#     print(row)
# print("sub_result:")
# for row in sub_result:
#     print(row)

# import math
# r = 5
# area = math.pi *(r**2)
# print(area)
#
# import numpy as np
# r = 5
# area = np.pi *(r**2)
# print(area)
#
# import math
# r = 5
# area = math.pi * math.pow(r, 2)
# print(area)


# from math import sqrt
# def nthFib(n):
#     #compute the nth fibonacci number
#     res = (((1+sqrt(5))**n)-((1-sqrt(5)))**n)/(2**n*sqrt(5))
#     #format and print the number
#     print(int(res),'is a',str(n)+'th Fibonacci number.')
# nthFib(12)

# def Fibonacci(n):
#     if n < 0:
#         print("invalid input")
#     elif n == 1:
#         return 0
#     elif n == 2:
#         return 1
#     else:
#         return Fibonacci(n-1) +  Fibonacci(n-2)
#
# print(Fibonacci(10))


# def add(a,b):
#     return a+b
# a = 15
# b = 12
# res = add(a,b)
# print(res)


# def find_even_or_odd(b):
#     if b % 2 == 0:
#         print("even no")
#     else:
#         print("odd no")
#
# find_even_or_odd(10)

# def find_even_or_odd(b):
#     if b % 2 == 0:
#         print("even no")
#     else:
#         print("odd no")
# a = int(input("enter no to find:"))
# find_even_or_odd(a)

# def pass_or_fail(mark):
#     if mark >= 35 and mark <= 100:
#         print("pass")
#     elif mark > 100 or mark < 0:
#         print("invalid input")
#     else:
#         print("fail")
# score = int(input("enter a score to find pass or fail: "))
# pass_or_fail(score)


# r1 = int(input("Enter a number: "))
# r2 = int(input("Enter a number: "))
# for i in range(r1,r2):
#     print(i)
#
# str1 = ""
# str = "askar"
# for i in str:
#     str1 = i + str1
# print(str1)

#get some i/p by dict and print separate key pair:

# a_dict = {"name": "askar","age":12}
# print(a_dict)
# print(a_dict["name"])
# print(a_dict["age"])

#get i/p for a and b and pass it the function called print_range()
#let function print numbers from ato b:

# def print_range_ele(r1, r2):
#     for i in range(r1,r2):
#         print(i)
# a = int(input("Enter the initial number: "))
# b = int(input("Enter the final number: "))
#
# print_range_ele(a,b)

s_username = "emc"
s_password ="123"
uname = input("enter username: ")
password = input("enter password: ")
def validate():
    if uname == s_username and password == s_password:
        return True
    else:
        return False
res = validate()
print(res)











