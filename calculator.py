#!/usr/bin/env python3
"""
Simple Console Calculator Application
Performs basic arithmetic operations with user input validation
"""

def display_menu():
    """Display the calculator menu options"""
    print("\n" + "="*50)
    print("          CONSOLE CALCULATOR")
    print("="*50)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Exit")
    print("="*50)

def get_number(prompt):
    """Get a valid number from user input"""
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def perform_operation(choice, num1, num2):
    """Perform the selected mathematical operation"""
    operations = {
        1: lambda x, y: x + y,
        2: lambda x, y: x - y,
        3: lambda x, y: x * y,
        4: lambda x, y: x / y if y != 0 else None,
        5: lambda x, y: x ** y
    }
    
    if choice in operations:
        if choice == 4 and num2 == 0:
            return None, "Error: Division by zero is not allowed!"
        result = operations[choice](num1, num2)
        return result, None
    return None, "Invalid operation!"

def get_operation_symbol(choice):
    """Get the symbol for the operation"""
    symbols = {
        1: "+",
        2: "-",
        3: "*",
        4: "/",
        5: "^"
    }
    return symbols.get(choice, "?")

def main():
    """Main calculator loop"""
    print("\nWelcome to the Console Calculator!")
    print("This calculator performs basic arithmetic operations.")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("\nEnter your choice (1-6): "))
        except ValueError:
            print("Invalid input! Please enter a number between 1 and 6.")
            continue
        
        if choice == 6:
            print("\nThank you for using the Console Calculator!")
            print("Goodbye!")
            break
        
        if choice < 1 or choice > 5:
            print("Invalid choice! Please select a number between 1 and 5.")
            continue
        
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        
        result, error = perform_operation(choice, num1, num2)
        
        if error:
            print(f"\n{error}")
        else:
            symbol = get_operation_symbol(choice)
            print(f"\nResult: {num1} {symbol} {num2} = {result}")

if __name__ == "__main__":
    main()

