# Q36. Write a python code to demonstrate break statement with while loop.
def demonstrate_break_while():
    """
    Q36: Demonstrates using the 'break' statement within a 'while' loop.
    The loop is designed to run indefinitely (True) but is terminated when a condition is met.
    """
    print("--- Q36: Demonstration of 'break' with 'while' loop (Finding the number 7) ---")

    count = 1
    target = 7

    while True: # Loop runs indefinitely until explicitly broken
        print(f"Current count: {count}")
        
        # Check the condition to terminate the loop early
        if count == target:
            print(f"Target number {target} reached. Executing break.")
            break  # Immediately exits the while loop
        
        # Increment the counter
        count += 1
        
        # Safety limit to prevent accidental infinite loop in case of logic error
        if count > 10:
            print("Safety limit reached. Stopping.")
            break
    
    print("The code execution continues outside the loop.")

if __name__ == "__main__":
    demonstrate_break_while()
    
print("code executed by irfan(erp:0231bca207)")
