# 1. Create a class named as Dog 
# Send its name and breed as parameters to object and print . 
# Create 5 objects of dog class and print values .

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Name:", self.name)
        print("Breed:", self.breed)


d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Golden Retriever")
d4 = Dog("Max", "Pug")
d5 = Dog("Buddy", "Beagle")

d1.display()
print()

d2.display()
print()

d3.display()
print()

d4.display()
print()

d5.display()


# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#Print all details and if year is less than 2000 print “ {car name } should go in scrap .

class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")


c1 = Car("Swift", "Maruti", "Red", 1998)
c2 = Car("Fortuner", "Toyota", "Black", 2022)

c1.display()
print()

c2.display()
