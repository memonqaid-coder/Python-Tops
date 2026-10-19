#Create a basic calculator program that takes two numbers and an operator (+, -, *, /) as input, performs the correct operation using typecasting, and prints the result. If the user enters an invalid operator, print an error message.
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operator = input("Enter an operator (+, -, *, /): ")
if operator == '+':
    result = num1 + num2
    print(f"The result of {num1} + {num2} is: {result}")
elif operator == '-':
    result = num1 - num2
    print(f"The result of {num1} - {num2} is: {result}")
elif operator == '*':
    result = num1 * num2
    print(f"The result of {num1} * {num2} is: {result}")
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"The result of {num1} / {num2} is: {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator. Please enter +, -, *, or /.")
    