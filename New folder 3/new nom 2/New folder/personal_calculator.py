# Personal Information & Simple Calculator

# Ask for user's information
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Ask for two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform calculations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Division
if num2 != 0:
    division = num1 / num2
else:
    division = "Cannot divide by zero"

# Display information
print("\nHello,", name + "!")
print(f"Your age is {age}.")

# Display calculation results
print("\nAddition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)