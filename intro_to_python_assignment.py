#basic calculator
print("Welcome to the calculator")

def calculator():
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))
    operation = input("which operation would you like to perform, addition(+), subtraction(-), division(/), multiplication(x): ").strip().lower()

    if operation == "addition" or operation == "+":
        return number1 + number2
    
    elif operation == "subtraction" or operation == "-":
        return number1 - number2
    
    elif operation == "division" or operation == "/":
        if number2 == 0:
            return "cannot divide by zero"
        else:
            return number1 / number2
    
    elif operation == "multiplication" or operation == "x":
        return number1 * number2
    
    else:
        return "please enter a valid operation"

answer = calculator()
print("The answer is: " + str(answer))
    