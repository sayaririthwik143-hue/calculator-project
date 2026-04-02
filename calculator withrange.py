for i in range(3):
    print("\n--- Calculator ---")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Result =", a + b)
    elif choice == "2":
        print("Result =", a - b)
    elif choice == "3":
        print("Result =", a * b)
    elif choice == "4":
        if b != 0:
            print("Result =", a / b)
        else:
            print("Cannot divide by zero")
    else:
        print("Invalid choice")