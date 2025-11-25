
while True:
    print("\n--- Smart Calculator ---")

    num1 = float(input("Enter first number (num1): "))
    num2 = float(input("Enter second number (num2): "))

    if num1 >= 0:
        print("num1 is Positive")
    else:
        print("num1 is Negative")

    if num2 >= 0:
        print("num2 is Positive")
    else:
        print("num2 is Negative")

    print("\nChoose operation:")
    print("+  for Addition")
    print("-  for Subtraction")
    print("*  for Multiplication")
    print("/  for Division")
    print("** for Power")

    op = input("Enter operation: ")

    if op == "+":
        result = num1 + num2
        print(f"Result = {result}")
    elif op == "-":
        result = num1 - num2
        print(f"Result = {result}")
    elif op == "*":
        result = num1 * num2
        print(f"Result = {result}")
    elif op == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"Result = {result}")
        else:
            print("Error: Cannot divide by zero!")
    elif op == "**":
        result = num1 ** num2
        print(f"Result = {result}")
    else:
        print("Invalid operation!")

    print("\n--- Comparing Numbers ---")
    if num1 > num2:
        print("num1 is Greater than num2")
    elif num1 < num2:
        print("num1 is Smaller than num2")
    else:
        print("num1 is Equal to num2")

    again = input("\nDo you want to calculate again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break
