# --- 1. Define Functions for Operations ---

def add(num1, num2):
    """Adds two numbers."""
    return num1 + num2

def subtract(num1, num2):
    """Subtracts two numbers."""
    return num1 - num2

def multiply(num1, num2):
    """Multiplies two numbers."""
    return num1 * num2

def divide(num1, num2):
    """Divides two numbers, handling division by zero."""
    if num2 == 0:
        return "Error: Cannot divide by zero!"
    return num1 / num2

# --- 2. Main Logic and User Interface ---

def calculator():
    # Print the available operations to the user
    print("\nSelect operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    while True:
        # Get user input for the choice
        choice = input("Enter choice (1/2/3/4): ")

        # Validate the choice
        if choice in ('1', '2', '3', '4'):
            try:
                # Get the numbers and convert them to floating-point numbers
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue # Go back to the start of the loop

            # Use conditional logic (if/elif/else) to call the correct function
            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
            
            # Ask the user if they want to perform another calculation
            next_calculation = input("\nDo you want to perform another calculation? (yes/no): ")
            if next_calculation.lower() != 'yes':
                break
        else:
            print("Invalid Choice. Please enter a number between 1 and 4.")

# Run the calculator function when the script is executed
if __name__ == "__main__":
    calculator()