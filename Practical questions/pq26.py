# Q26. Write a python code to demonstrate multiple inputs, variable inputs and integer inputs and separate them by spaces.
def read_multiple_inputs():
    """
    Q26: Demonstrates reading multiple integer inputs from a single line,
    where values are separated by spaces.
    
    The program uses input().split() to separate the string and map(int, ...)
    to convert all parts to integers simultaneously.
    """
    print("--- Q26: Multiple Space-Separated Integer Inputs ---")
    print("Enter multiple integers separated by spaces (e.g., 10 20 30 40):")
    
    try:
        # Read the line, split it by spaces, and map each part to an integer
        var1, var2, var3, *remaining_vars = map(int, input().split())
        
        # Demonstrating individual variable assignments (multiple/variable inputs)
        print(f"\nFirst Input (var1): {var1}, Type: {type(var1).__name__}")
        print(f"Second Input (var2): {var2}, Type: {type(var2).__name__}")
        print(f"Third Input (var3): {var3}, Type: {type(var3).__name__}")
        
        # The remaining inputs are collected as a list
        print(f"Remaining Inputs (*remaining_vars): {remaining_vars}, Type: {type(remaining_vars).__name__}")
        
    except ValueError:
        print("\nInvalid input. Please ensure all values are integers and separated by spaces.")
    except Exception as e:
        print(f"\nAn error occurred during input: {e}")

if __name__ == "__main__":
    read_multiple_inputs()
    
print("code executed by irfan(erp:0231bca207)")