a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Performing operations
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

# Checking for division by zero
if b != 0:
    print("Division:", a / b)
else:
    print("Division: Cannot divide by zero")
