
# ---------------------------
# تعریف یک تابع ساده
def greet():
    # این چاپ فقط زمانی اجرا می‌شود که تابع فراخوانی شود
    print("Hello from a function")

# ---------------------------
# فراخوانی تابع
def my_function():
    print("Hello from a function")

my_function()
my_function()
my_function()

# ---------------------------
# تبدیل فارنهایت به سانتیگراد
def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(95))
print(fahrenheit_to_celsius(50))

# ---------------------------
# return
def get_greeting():
    return "Hello from a function"

msg = get_greeting()
print(msg)
print(get_greeting())

# ---------------------------
# pass
def future_function():
    pass

future_function()

# ---------------------------
# arguments
def add_numbers(num1, num2):
    sum_val = num1 + num2
    print("Sum:", sum_val)

add_numbers(5, 4)

# ---------------------------
# argument
def greet_person(name):
    print("Hello", name)

greet_person("John")

# ---------------------------
# parameter vs argument
def say_hi(name):
    print("Hello", name)

say_hi("Emil")

# ---------------------------
# correct number of arguments
def full_name(fname, lname):
    print(fname + " " + lname)

full_name("Emil", "Refsnes")

# ---------------------------
# default value
def welcome(name="friend"):
    print("Hello", name)

welcome("Emil")
welcome("Tobias")
welcome()
welcome("Linus")

# ---------------------------
# send list or dict
def print_fruits(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["apple", "banana", "cherry"]
print_fruits(my_fruits)

def print_person(person):
    print("Name:", person["name"])
    print("Age:", person["age"])

my_person = {"name": "Emil", "age": 25}
print_person(my_person)

# ---------------------------
# local scope
def greet_local():
    message = "Hello"
    print("Local:", message)

greet_local()

# ---------------------------
# global scope
message = "Hello"

def greet_global():
    print("Local:", message)

greet_global()
print("Global:", message)

# ---------------------------
# nonlocal
def outer():
    message = "local"

    def inner():
        nonlocal message
        message = "nonlocal"
        print("inner:", message)

    inner()
    print("outer:", message)

outer()

# ---------------------------
# nested function
def myfunc():
    x = 300

    def myinnerfunc():
        print(x)

    myinnerfunc()

myfunc()

# ---------------------------
# recursion
def countdown(n):
    if n <= 0:
        print("Done!")
    else:
        print(n)
        countdown(n - 1)

countdown(5)

# ---------------------------
# factorial recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))

# ---------------------------
# fibonacci recursion
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(7))

# ---------------------------
# input example
# name = input("Enter your name: ")
# print("Hello,", name)

