from .AddandSub import addition, subtraction
from .MUlandDiv import division, multiplication


def calculate(a, b):
    print("Addition:", addition(a, b))
    print("Subtraction:", subtraction(a, b))
    print("Multiplication:", multiplication(a, b))
    print("Division:", division(a, b))
