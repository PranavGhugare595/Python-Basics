
history = []

while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Floor Division")
    print("8. Calculation History")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 9:
        print("Thank you for using calculator!")
        break

    elif choice == 8:
        print("\n===== CALCULATION HISTORY =====")

        if len(history) == 0:
            print("No calculation history available")
        else:
            for item in history:
                print(item)

    elif choice >= 1 and choice <= 7:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            result = a + b
            operation = "+"

        elif choice == 2:
            result = a - b
            operation = "-"

        elif choice == 3:
            result = a * b
            operation = "*"

        elif choice == 4:
            if b != 0:
                result = a / b
                operation = "/"
            else:
                print("Cannot divide by zero")
                continue

        elif choice == 5:
            if b != 0:
                result = a % b
                operation = "%"
            else:
                print("Cannot perform modulus by zero")
                continue

        elif choice == 6:
            result = a ** b
            operation = "**"

        elif choice == 7:
            if b != 0:
                result = a // b
                operation = "//"
            else:
                print("Cannot perform floor division by zero")
                continue

        print("Result:", result)

        record = str(a) + " " + operation + " " + str(b) + " = " + str(result)
        history.append(record)

    else:
        print("Invalid choice")
