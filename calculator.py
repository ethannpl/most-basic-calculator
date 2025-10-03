x = int(input("Premier nombre: "))
y = int(input("Deuxième nombre: "))

op = input("Chosis une opération (+, -, *, /): ")

if op == "+":
    print(x + y)
elif op == "-":
    print(x - y)
elif op == "*":
    print(x * y)
elif op == "/":
    print(x / y)
else:
    print("Opération pas possible")