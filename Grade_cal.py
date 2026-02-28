import sys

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

def calculator(a, op, b):
    print("=============================")
    print("   Simple Python Calculator  ")
    print("=============================")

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
        sys.exit(1)

    func, operation_name = operations[op]
    result = func(a, b)

    print("-----------------------------")
    print(f"Operation : {operation_name}")
    print(f"Result    : {a} {op} {b} = {result:.2f}")
    print("=============================")

if __name__ == "__main__":
    # ✅ If run by Jenkins - use command line arguments
    if len(sys.argv) == 4:
        a = float(sys.argv[1])
        op = sys.argv[2]
        b = float(sys.argv[3])
        calculator(a, op, b)

    # ✅ If run manually by you - use input()
    else:
        try:
            a = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /, %, ^): ").strip()
            b = float(input("Enter second number: "))
            calculator(a, op, b)
        except ValueError as e:
            print(f"ERROR: {e}")
