# Q39. Write a python code to demonstrate try and except and finally.
def demonstrate_try_except_finally(filename):
    """
    Q39: Demonstrates 'try', 'except', and 'finally'.
    The 'finally' block always executes, regardless of whether an exception occurred.
    It is typically used for cleanup operations.
    """
    print(f"--- Q39: Demonstration of 'try', 'except', and 'finally' (File Simulation) ---")
    file_handle = None
    
    try:
        print(f"1. Attempting to open file: {filename} (in 'try' block)")
        
        # Simulate opening a resource; we'll force an error if filename is "error.txt"
        if filename == "error.txt":
            raise FileNotFoundError(f"Simulated error: File {filename} not found.")
        
        # Assume successful opening if no error
        file_handle = f"Resource_for_{filename}" 
        print(f"2. Resource '{file_handle}' is now open.")
        
    except FileNotFoundError as e:
        # Executes if a FileNotFoundError occurs
        print(f"3. 'except' block executed: Caught error: {e}")
        
    finally:
        # Executes regardless of whether an exception occurred (success or failure)
        print(f"4. 'finally' block executed: Performing cleanup.")
        if file_handle:
            print(f"5. Closing resource '{file_handle}'.")
        else:
            print("5. No resource was successfully opened, skipping close.")
            
    print("\n6. Program completed successfully.")

if __name__ == "__main__":
    # Case 1: Success (runs try, finally)
    demonstrate_try_except_finally("data.txt")
    
    print("\n" + "="*50 + "\n")
    
    # Case 2: Failure (runs try, except, finally)
    demonstrate_try_except_finally("error.txt")
    
print("code executed by irfan(erp:0231bca207)")
