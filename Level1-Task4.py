def calculator():
    # Prompt the user to enter the first number
    num1 = float(input("Enter the first number: "))
    
    # Prompt the user to enter the second number
    num2 = float(input("Enter the second number: "))
    
    # Prompt the user to enter an operator
    operator = input("Enter an operator (+, -, *, /, %): ")
    
    # Perform the operation based on the operator entered
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error: Division by zero is not allowed."
    elif operator == '%':
        if num2 != 0:
            result = num1 % num2
        else:
            result = "Error: Division by zero is not allowed."
    else:
        result = "Invalid operator. Please use one of the following: +, -, *, /, %"
    print("Result:", result)
calculator()
