
import json

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Can not divide by zero"

def main():

    try:
        with open("history.json", "r") as file:
            history = json.load(file)
    except FileNotFoundError:
        history = []

    print("Here's a list of your earlier calculations: ")

    for item in history:
        print(item)

    flag = True

    while flag:
        print("Starting new calculations: ")
        while True:
            try:
                num1 = float(input("Enter the first number: "))
                break
            except ValueError:
                print("Invalid input! Please enter a valid number.")
                

        while True:
            oprtr = input("Enter the operator (+, -, *, /): ").strip()
            if oprtr in ["+", "-", "*", "/"]:
                break
            else:
                print("Please enter a valid operator: ")

        while True:
                try:
                    num2 = float(input("Enter the second number: "))
                    break
                except ValueError:
                    print("Invalid input! Please enter a valid number.")
        
        if oprtr == "+":
            result = add(num1, num2)
            print(result)
        elif oprtr == "-":
            result = subtract(num1, num2)
            print(result)
        elif oprtr == "*":
            result = multiply(num1, num2)
            print(result)
        elif oprtr == "/":
            result = divide(num1, num2)
            print(result)
        else:
            print("Invalid operation")

        if isinstance(result, (int, float)):
            history.append(f"{num1} {oprtr} {num2} = {result}")   

        user_input = input("Do you want to run another calculation(Y/N): ").strip().upper()

        while user_input not in ["Y", "N"]:
            print("Invalid user input: ")
            user_input = input("Please enter Y or N: ").strip().upper()
        if user_input == 'Y':
            flag = True
        elif user_input == 'N':
            flag = False
            print("Thank you for calculating, see you next time!")

        with open("history.json", "w") as file:
            json.dump(history, file)

if __name__ == "__main__":
    main()



