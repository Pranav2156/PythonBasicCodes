# a = 10
#
# b = 20
#
#
# if a > b:
#     print("a is greater than b")bala
# else:
#     print("b is greater than a")
##
# age = int(input("Enter Your age:"))
##
# if age>=18:
#    print("You can vote")
#
# else:
#    print("you cant vote")

# min_bal = 2000
# balance = 8000
# withdrawamt = int(input("Enter Amount to withdraw:"))
#
# if withdrawamt > min_bal:
#     print("insufficient Balance")
# else:
#     balance = balance - withdrawamt
#     print("Current balance is:", balance)

# try:
#     num = int(input("Enter a Number:"))
#     result = 100 / num
#     print(result)
#
# except ZeroDivisionError:
#     print("Division by zero")
# except ValueError as e:
#     print("Error:", str(e))
# except NameError:
#     print("You have done something wrong")
# finally:
#     print("Done")
#
# for x in range(10, 21):
#     print(x)
sum = 0
# for x in range(10, 21):
#     sum += x
#     print("sum =", sum)
#
# for x in range(10, 21, 5):
#     print(x)
#
# student_list = ["Pranav", "Sahil", "Anil", "Amit"]
# for student in student_list:
#     print(student)
#
# print(student_list[2])

# Employee_List = ["Jensen", "Elon", "Bill", "Patrik"]
#
# Employee_List.append("Jeff")
#
#
# Employee_List.remove("Patrik")
# del Employee_List[0]
# print(Employee_List)
#
# for employee in Employee_List:
#     print(employee)
#

# num1 = int(input("Enter First Number:"))
# num2 = int(input("Enter Second Number:"))
# num3 = int(input("Enter Third Number:"))
#
# if(num1 > num2 and num1 > num3):
#     print("Num1 is Greatest")
# elif(num2 > num1 and num2 > num3):
#     print("Num2 is Greatest")
# else:
#     print("Num3 is Greatest")
#
# Temp = int(input("Enter Temp:"))
#
# print(f"Temp in celsius is {(Temp - 32)*(5/9)}")
#

# text = "This is a test"
#
# vowels = "aeiou"
# fountvowel = ""
# count = 0
#
# for char in text.lower():
#
#     if char in vowels and char not in fountvowel:
#         fountvowel += char
#         count+=1
# print("Vowels found are:",fountvowel)
# print("Total vowels are:",count)

# Num_List = [34,5,55,20,10,2,50,100]
# lst = []
#
# for i in Num_List:
#     if(i%5 == 0):
#         lst.append(i)
#         # print(f"{i} is Divisible is 5")
#
# print(lst)
#
# print("for Unique Stuff\n")
#
# uniqueList = list(set(lst))
#
# print(uniqueList)


# year = int(input("Enter a Number:"))
#
# if ((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
#     print("Year is Leap Year")
# else:
#     print("year is not a leap year")
#
# import math 
# radius = int(input("Enter Radious of circle:"))
#
# def Area(radius):
#     print("Area of circle is:",math.pi * (radius **2))
#
# Area(radius)

# p = 1000
# r =2 
# t = 5
#
# def SI(p,r,t):
#     print("SI:",(p*r*t)/100)
#
# SI(p,r,t)
#

# country_capitals = {
#     "USA": "Washington, D.C.",
#     "Canada": "Ottawa",
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "Nepal": "Kathmandu"
# }
#
# print(country_capitals.keys())
# print(country_capitals.values())
#
# def getCapital(countries,country):
#     capital = countries.get(country)
#     print("capital = ",capital)
#
# getCapital(country_capitals,"India")


students = {
    "Rahul": 85,
    "Amit": 90,
    "Priya": 78,
    "Sneha": 95,
    "Rohan": 88
}

print(students.keys())
print(students.values())

def getMarks(students, name):
    marks = students.get(name)
    print("marks =", marks)

getMarks(students, "Priya")
