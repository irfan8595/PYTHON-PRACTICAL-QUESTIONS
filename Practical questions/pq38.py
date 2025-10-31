# Q38. Write a python code to demonstrate try and except and else.
def demonstrate_try_except_else(a, b):
    """
    Q38: Demonstrates using 'try', 'except', and 'else'.
    The 'else' block runs only if the 'try' block completes without any exceptions.
    """
    print(f"--- Q38: Demonstration of 'try', 'except', and 'else' (Division: {a} / {b}) ---")
    result = None
    
    try:
        print("Attempting operation in 'try' block...")
        result = a / b
        
    except ZeroDivisionError:
        # Executes if exception occurs
        print("\n'except' block executed: Caught a ZeroDivisionError.")
        result = 0
        
    else:
        # Executes ONLY if NO exception occurs in the 'try' block
        print("\n'else' block executed: No exception occurred.")
        print(f"The calculation was successful. Result: {result}")

    print(f"\nFinal result: {result}")
    print("Code outside the structure.")

if __name__ == "__main__":
    # Case 1: Success (runs 'else' block)
    demonstrate_try_except_else(10, 5)
    
    print("\n" + "="*50 + "\n")
    
    # Case 2: Failure (runs 'except' block)
    demonstrate_try_except_else(10, 0)
    
print("code executed by irfan(erp:0231bca207)")
