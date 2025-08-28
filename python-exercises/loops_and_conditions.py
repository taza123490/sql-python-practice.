python-exercises/loops_and_conditions.py
# Simple loop and condition practice

names = ["Alice", "Bob", "Charlie", "Diana"]

for name in names:
    if name.startswith("C"):
        print(f"{name} starts with C")
    else:
        print(f"{name} does not start with C")# A very simple calculator function

def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Unknown operation"

print(calculator(10, 5, "add"))
print(calculator(10, 5, "divide"))
