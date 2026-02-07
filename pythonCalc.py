def calculate(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            print("Cannot divide by zero")
            return a
        return a / b
    else:
        print("Invalid operator")
        return a

n1 = 0
while True:
    op = input("Enter operator (+, -, *, /, =): ")

    if op == '=':
        break

    n2 = float(input("Enter number: "))
    n1 = calculate(n1, n2, op)

print("Result:", n1)
