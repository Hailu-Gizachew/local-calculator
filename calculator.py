def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error: Division by zero"

print("--- Simple Calculator ---")
print("Addition (5 + 3):", add(5, 3))
print("Subtraction (10 - 4):", subtract(10, 4))
print("Multiplication (6 * 7):", multiply(6, 7))
print("Division (15 / 3):", divide(15, 3))