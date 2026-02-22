from sympy import symbols, diff, integrate, sympify

x = symbols('x')

print("Enter function in terms of x (example: x**2 + 3*x): ")
expr_input = input()

expr = sympify(expr_input)

print("1. Differentiate")
print("2. Integrate")

choice = input("Choose option (1/2): ")

if choice == '1':
    result = diff(expr, x)
    print("Derivative:", result)
elif choice == '2':
    result = integrate(expr, x)
    print("Integral:", result)
else:
    print("Invalid choice")