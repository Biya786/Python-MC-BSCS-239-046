# Assignment 1: Python Basics

# 1. Variables and Data Types
age = 20                   # Integer
height = 5.9               # Float
name = "Inam"              # String
is_student = True          # Boolean

# Print variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student?", is_student)

# 2. Multiple variable assignment
x, y, z = 10, 20, 30
print("x:", x, "y:", y, "z:", z)

# 3. Basic arithmetic operations
a = 15
b = 4
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulo:", a % b)
print("Exponent:", a ** b)

# 4. String operations
greeting = "Hello"
place = "World"
full_greeting = greeting + " " + place
print(full_greeting)

# String repetition
print(greeting * 3)

# String formatting
print(f"My name is {name} and I am {age} years old.")

# 5. If-Else Statement
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# 6. Nested If-Else
if height >= 6:
    print("You are tall.")
elif height >= 5:
    print("You are of average height.")
else:
    print("You are short.")

# 7. Checking string condition
if "Hello" in greeting:
    print("Greeting contains 'Hello'.")
else:
    print("Greeting does not contain 'Hello'.")
