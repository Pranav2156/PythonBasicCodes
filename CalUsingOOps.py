class Calculator:
   def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2

   def Addition(self):
        print("Addition is:",self.num1+self.num2)
        
   def Substraction(self):
        print("Substraction is:",self.num1-self.num2)

   def Multiplication(self):
        print("Multiplication is:",self.num1*self.num2)

   def Division(self):
        print("Division is:",self.num1 / self.num2)


c1 = Calculator(10,2)

c1.Addition()
print()

c1.Multiplication()
print()

c1.Substraction()
print()

c1.Division()
    
