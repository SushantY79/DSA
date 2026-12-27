try: 
    a= int(input("Enter first number :"))
    b = int(input("Enter second number :"))

    result = a / b

    print("Division =", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Invalid input. Please enter numeric values.")

finally:
    print("Execution completed.")