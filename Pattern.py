# num = int(input("Enter a Number:"))
#
# for i in range(1,6):
#     for j in range(i):
#         print(j,end="")
#     print("\n")
#
# num = int(input("Enter a Number:"))
# Savednum = num
# Revnum = 0
# while True:
#     if(num == 0):
#         break
#     else:
#         digit = num %10
#         num = num // 10
#         Revnum = Revnum * 10 + digit
#
# print(Revnum)
#
# if(Revnum == Savednum):
#     print("Given Number is Pallindrome")
# else:
#     print("Number is not Pallindrome")

# num1 = int(input("Enter First Number:"))
# num2 = int(input("Enter Second Number:"))
# sum =0
#
# for i in range(num1,num2+1):
#     sum += i
#
# print(sum)
#
# lst = [1,2,3,12,5,6]
#
# largest = lst[0]
#
# for i in lst:
#    largest = min(largest,i)
#
# print(largest)
#
# lst = [1,2,3,4,5,6,7,7,8,9,10]
# EvenCount = 0
# OddCount = 0
# NotOddOrEven =0
#
#
# for i in lst:
#     if i % 2 == 0:
#         EvenCount+=1
#     elif i == 0 or i == 1:
#         NotOddOrEven+=1
#     else:
#         OddCount+=1
#
# print(f"Even Count is:{EvenCount}\nOdd Count is:{OddCount}\nOthers are:{NotOddOrEven}")
#
#

def Addition(a,b):
    print("Addition:", a + b)

def Substraction(a,b):
            print("Substraction:", a - b)


def Multiplication(a,b):
        print("Multiplication:", a * b)


def division(a,b):
    print("division:",a/b)


a = int(input("Enter first Number:"))
b = int(input("Enter Second Number:"))

choise = input("Enter Operation:")

match choise:
    case "+":
        Addition(a,b)
    case "-":
        Substraction(a,b)
    case "*":
        Multiplication(a,b)
    case "/":
        division(a,b)
    case _:
        print("Invalid")
