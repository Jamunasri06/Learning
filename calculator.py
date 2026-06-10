while True:

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Addition =", a + b)

    elif choice == 2:
        print("Subtraction =", a - b)

    elif choice == 3:
        print("Multiplication =", a * b)

    elif choice == 4:
        print("Division =", a / b)

    elif choice == 5:
        print("Program Ended")
        break

    else:
        print("Enter a valid choice")