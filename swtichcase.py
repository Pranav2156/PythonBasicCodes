a = int(input("Enter first Number:"))
b = int(input("Enter Second Number:"))

choise = input("Enter Operation:")

match choise:
    case "+":
        print("Addition:", a + b)
    case "-":
        print("Substraction:", a - b)
    case "*":
        print("Multiplication:", a * b)
    case "/":
        print("Substraction:", a / b)
    case _:
        print("Invalid")
