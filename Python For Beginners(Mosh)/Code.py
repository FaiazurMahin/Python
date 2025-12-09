import math

print("Hello World 😺")

print("*" * 10)

x = 1

y = 2

unit_price = 3

# Variables, Variable Naming

rating = 4.50

is_boolean = False

course_name = "Python"

print(rating)

print(len(course_name))

print(course_name[0])
print(course_name[-1])
print(course_name[0:3])
print(course_name[0:])
print(course_name[:3])

# Escape Sequences

# \' \"" \\  \n
course_author = "Sir \nX"
print(course_author)

# Concatenation/Formatted Strings

first = "Faiazur"
last = "Rahman"

full = f"{first} {last}"
print(full)

# String Methods/Object and Methods

course_desc = "python programming"
print(course_desc.capitalize())
print("py" in course_desc)

# Numbers/Arithmatic operators
print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 3)
print(10 // 3)
print(10 % 3)
print(10 ** 3)

print(round(2.9))
print(abs(-2.7))


# Math Module Python
print(math.ceil(2.2))


x = input("X: ")
y = int(x) + 1

print(f"x:{x}, y:{y}")

# int, bool. type, str, float etc etc...bool => "" 0 None => False

# Comparison Operators
# Conditional Statements

temperature = 15

if temperature > 30:
    print("It's Warm")
elif temperature > 20:
    print("It's Nice")
else:
    print("It's Cold")
print("Done")

# Ternary Operators

age = 12

message = "Eligible" if age >= 15 else "Not Eligible"

print(message)

# Logical Operators

# and or not

high_income = False
good_credit = True
student = True

if (high_income or good_credit) and not student:
    print("Eligible")
else:
    print("Not Eligible")

# Short Circuit Concept

# Chaining comparison operators

age = 20

if 15 <= age < 30:
    print("Okay")

# For Loops

for number in range(1, 10, 2):
    print("Attempt", number, number * ".")


# For Else
successful = False

for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times and failed")

# Nested Loop
for x in range(5):
    for y in range(3):
        print(f"{x}, {y}")

# Iterables-- like range

# list
for x in [1, 2, 3, 4]:
    print(x)
for x in "python":
    print(x)


# while loops
command = ""

while command.lower() != "quit":
    command = input(">")
    print("ECHO", command)


# Infinite loop
even_count = 0
for x in range(1, 10):
    if (x % 2 == 0):
        print(x)
        even_count += 1
print(f"We have {even_count} even numbers")


# functions

def greet():
    print("Hi there")
    print("Welcome aboard")


greet()

# args


def greet(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome aboard")


greet("Faiazur", "Rahman")

# types of functions - performs a task and returns a value


def greet_again(name):
    return f"Hi {name}"


message = greet_again("Faiaz")
print(message)

# keywords args


def increment(number, by):
    return number + by


print(increment(2, by=1))

# Default args


def increment(number, by=1):
    return number + by


print(increment(2, 5))

# *args

# collectyion of args


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5))
