def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("ERROR: Division by zero is not allowed!")
    return a / b

def modulus(a, b):
    return a % b

def power(a, b):
    return a ** b

def calculator():
    print("=============================")
    print("   Simple Python Calculator  ")
    print("=============================")
    try:
        a = float(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /, %, ^): ").strip()
        b = float(input("Enter second number: "))

        operations = {
            "+": (add, "Addition"),
            "-": (subtract, "Subtraction"),
            "*": (multiply, "Multiplication"),
            "/": (divide, "Division"),
            "%": (modulus, "Modulus"),
            "^": (power, "Power")
        }

        if op not in operations:
            print("ERROR: Invalid operator!")
            return

        func, operation_name = operations[op]
        result = func(a, b)

        print("-----------------------------")
        print(f"Operation : {operation_name}")
        print(f"Result    : {a} {op} {b} = {result:.2f}")
        print("=============================")

    except ValueError as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    calculator()