# Simple calculator program 

# Get input from the user 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
# Get the operation from the user
operation = input("Enter operation (+, -, *, /): ") 
# Perform the operation
if operation == '+':
    result = num1 + num2 
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2  
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error! Division by zero."
else:
    result = "Error! Invalid operation."
# Display the result
print("Result:", result)
# End of calculator program
# End of calculator program
# This is a simple calculator that performs basic arithmetic operations.
# It takes two numbers and an operation as input from the user and outputs the result.

# The calculator supports addition, subtraction, multiplication, and division.
# It also handles division by zero and invalid operations gracefully.
# The program is designed to be user-friendly and straightforward.
# You can run this code in any Python environment to perform basic calculations.

# The calculator can be extended to include more operations or features in the future.
# This code is a basic implementation of a calculator in Python.
# Feel free to modify and enhance it as needed.
# This code is a basic implementation of a calculator in Python.
