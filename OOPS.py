# class person:
#     dept = "IT"
#     def __init__(self,name,age,id):
#         self.name = name
#         self.age = age
#         self.id = id
#
#     def  getId(self):
#         return self.id
#
# p1 = person("Pranav",20,13)
#
# print(p1.name)
# print(p1.age)
#
# print(p1.getId())
# print(p1.dept)
#
#
# import math
#
# class circle:
#     def __init__(self,radius):
#         self.radius = radius
#
#     def GetArea(self):
#         return math.pi * (self.radius * self.radius)
#
#     def GetPerimeter(self):
#         return 2 * math.pi *(self.radius * self.radius)
#
# A1 = circle(4)
#
# print(f"Area is:{A1.GetArea():.2f}")
# print(f"Perimeter of Cicle is:{A1.GetPerimeter():.2f}")
#
# class Course_info:
#     collegeName = "Saraswati"
#
#     def __init__(self, course_name, number):
#         self.course_name = course_name
#         self.number = number
#
#     def showInfo(self):
#         print(f"My course is {self.course_name} of duration {self.number} at {self.collegeName}")
#
#
# course1 = Course_info("BE IT", 6)
# course1.showInfo()
#
class Bank:
    def __init__(self,ACNo,amt):
        self.ACNo = ACNo
        self.amt = amt
    
    def deposit(self,AmtToDepo):
        self.amt = amt + AmtToDepo

    def getBalance(self):
        print("Balance:",self.amt)



ACNo = 12345
amt = 10000
AmtToDepo = 50
b1 = Bank(ACNo,amt)
b1.deposit(AmtToDepo)
b1.getBalance()
