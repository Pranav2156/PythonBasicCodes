# class Vehicle:
#     def getVechicleClass(self):
#         print("Inside Vehicle Class")
#
# class SportCar(Vehicle):
#     def getSportCar(self):
#         print("Inside Sports Class")
#
# class Bike(SportCar):
#     def getBike(self):
#         print("Inside Bike Class")
#
# class Scooter(Bike):
#     def getScooter(self):
#         print("Inside Scooter Class")
#
#
# v1 = Scooter()
#
# v1.getScooter()
# v1.getBike()
# v1.getSportCar()
# v1.getVechicleClass()
#
# class family:
#     def family_info(self):
#         print("Inside family class")
#
# class father(family):
#     def father_info(self):
#         print("Inside Father Class! ")
#
# class daughter(father):
#     def daughter_info(self):
#         print("Inside daughter Class! ")                
#
# d = daughter()
# d.family_info()
# d.father_info()
# d.daughter_info()
#
# class Person:
#     def person_info(self, name, age):
#         print('Inside Person class')
#         print('Name:', name, 'Age:', age)
#
#
# class Company:
#     def company_info(self, company_name, location):
#         print('Inside Company class')
#         print('Name:', company_name, 'location:', location)
#
#
# class Employee(Person, Company):
#     def Employee_info(self, salary, skill):
#         print('Inside Employee class')
#         print('Salary:', salary, 'Skill:', skill)
#
#
# p1 = Employee()
# p1.Employee_info(10000,"Nothing")
# p1.company_info("Meta","USA")
# p1.person_info("Sahil",18)

class vehicle:
    def getVehicle(self):
        print('This is a parent class of vechicle')

class car(vehicle):
    def getCar(self):
        print("This is a vehicle class")

class truck(vehicle):
    def gettruck(self):
        print("This is a truck")

class SuperCar(truck,car, vehicle):
    def getSuperCar(self):
        print("This is Super car ")
              
Scar = SuperCar()

Scar.getSuperCar()
Scar.gettruck()
Scar.getCar()
Scar.getVehicle()
