def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


print(add(5, 3))
print(subtract(10, 4))
print(divide(5, 0))
print(divide(10, 2))
