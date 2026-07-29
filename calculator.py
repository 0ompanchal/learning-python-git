
a = int(input("Enter the value of A :"))
b = int(input("Enter the value of B :"))

operation = input("Enter the operation (+, -, *, /, %,): ")
if operation == "+":
    print(f"The value of {a} + {b} is {a+b}")
elif operation == "-":
    print(f"the value of {a} - {b} is {a-b}")
elif operation == "*":
    print(f"the value of {a}*{b} is {a*b}")
elif operation == "%":
    print(f"the value of {a}% {b} is {a%b}")
elif operation == "/":
    if b != 0:
        print(f"the value of {a}/{b} is {a/b}") 
    else:
        print("Error : Division by zero is not allowed.")
else:
    print("Invalid operation")
    
