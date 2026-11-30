# def deco_example(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper
#
#
# @deco_example
# def greet():
#     print("Hello world")
#
# greet()

def changeFunction(func):
    def inner():
        return func().upper()
    return inner

@changeFunction
def myfunction():
    return "HelloWorld"

@changeFunction
def otherFunction():
    return "Exit"

print(myfunction())
print(otherFunction())
