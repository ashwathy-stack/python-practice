print("====Python Calculator====")
#simple python calculator
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

#calculations
addition = a + b
subtraction = a - b
multiplication = a * b


print("\n---Calculator Results---")
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

# Division (avoid division by zero)
if b != 0:
    division = a / b
    print("Division:", division)
else:
    print("Division: Cannot divide by zero")

# Remainder
print("Remainder:", a % b if b != 0 else "Not possible")

# Power
print("Power:", a ** b)