# Q37. Write a python code to demonstrate try and except.
def demonstrate_try_except():
    """
    Q37: Demonstrates using 'try' and 'except' to handle a specific error (ZeroDivisionError).
    """
    print("--- Q37: Demonstration of 'try' and 'except' (Handling Division by Zero) ---")
    
    numerator = 10
    divisor = 0 # This will cause an error

    try:
        print(f"Attempting division: {numerator} / {divisor}")
        result = numerator / divisor
        print(f"Result: {result}") # This line will be skipped
        
    except ZeroDivisionError as e:
        # This block executes ONLY if a ZeroDivisionError occurs in the try block
        print("\nAn error occurred!")
        print(f"Error Type: {type(e).__name__}")
        print("We caught a ZeroDivisionError: Cannot divide by zero.")
        result = None
        
    except TypeError:
        # Catching other types of errors (e.g., if divisor was a string)
        print("A different error occurred, such as a TypeError.")
        
    print(f"\nFinal result value (if calculated): {result}")
    print("Program continues execution after handling the error.")

if __name__ == "__main__":
    demonstrate_try_except()
    
print("code executed by irfan(erp:0231bca207)")
