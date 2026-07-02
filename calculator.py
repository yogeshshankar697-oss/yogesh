print("* simple calculator *")
print("operation: +(add), -(subtract), *(multiply), /(divide)")
print("type 'exit' to quit the program")

while True:
    # get the first number
    user_input1 = input("Enter the first number (or type 'exit' to quit): ").strip()
    if user_input1.lower() == 'exit':
        break

    try:
        num1 = float(user_input1)
    except ValueError:
        print("Invalid number. Please enter a valid numeric value.")
        continue

    # get the operation
    operation = input("Enter the operation (+, -, *, /): ").strip()
    if operation.lower() == 'exit':
        break

    if operation not in ['+', '-', '*', '/']:
        print("Invalid operation. Please choose +, -, *, or /.")
        continue

    # get the second number
    user_input2 = input("Enter the second number (or type 'exit' to quit): ").strip()
    if user_input2.lower() == 'exit':
        break

    try:
        num2 = float(user_input2)
    except ValueError:
        print("Invalid number. Please enter a valid numeric value.")
        continue

    # perform the operation
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    else:
        if num2 == 0:
            print("Cannot divide by zero.")
            continue
        result = num1 / num2

    # display the result
    print(f"Result: {result}")