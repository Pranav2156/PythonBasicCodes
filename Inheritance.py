# import math
#
# class shape:
#     def calc_area(self):
#         pass
#
#     def calc_peri(self):
#         pass
#
# class circle(shape):
#     def __init__(self,r):
#         self.r = r
#
#     def calc_area(self):
#         return math.pi * (self.r ** 2)
#
#     def calc_peri(self):
#         return 2 * math.pi * (self.r ** 2)
#
#
# c1 = circle(9)
#
# print("Area is:",c1.calc_area())
# print("Circumference is:",c1.calc_peri())
#
#
# class Animal:
#     def __init__(self,name,legs):
#         self.name = name
#         self.legs = legs
#
#     def getName(self):
#         pass
#
#     def getLegs(self):
#         pass
#
# class Dog(Animal):
#     def getName(self):
#         print("Name of Animal is:",self.name)
#
#     def getLegs(self):
#         print("Legs:",self.legs)
#
#
# a1 = Dog("Dog",4)
#
#
# a1.getName()
# a1.getLegs()
#
# Using super keyword
#
class Company:
    def get_company_name(self):
        print("Inside Parent Class")
        return "Google"

class Employee(Company):
    def info(self):
        c_name = super().get_company_name()
        print("He works at:",c_name)


c1 = Employee()

c1.info()
