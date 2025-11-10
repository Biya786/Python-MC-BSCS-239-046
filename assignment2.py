# Assignment 2: Strings, Boolean, and User Input

# 1. String variable
name = input("Enter your name: ")
print("Your name is:", name)

# 2. Boolean variable
is_student = True
print("Are you a student?", is_student)

# 3. Taking input from the user
age = int(input("Enter your age: "))
print("Your age is:", age)

height = float(input("Enter your height in feet: "))
print("Your height is:", height)

city = input("Enter your city: ")
print("You live in:", city)

# 4. Using if-else with user input
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# 5. Boolean check example
likes_python = input("Do you like Python? (yes/no): ").lower() == "yes"
print("Likes Python:", likes_python)
