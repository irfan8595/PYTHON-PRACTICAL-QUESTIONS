# Q28. Write a python code to demonstrate multiple inputs, variable inputs and integer inputs and separate them by commas.
def read_multiple_inputs_comma():
    """
    Q28: Demonstrates reading multiple integer inputs from a single line,
    where values are separated by commas.
    
    The program uses input().split(',') and map(int, ...) after stripping
    potential surrounding whitespace from each element.
    """
    print("--- Q28: Multiple Comma-Separated Integer Inputs ---")
    print("Enter multiple integers separated by commas (e.g., 10, 20, 30, 40):")
    
    try:
        # Read the line, split it by commas
        input_list_str = input().split(',')
        
        # Strip whitespace from each item and map to integers
        # We use a list comprehension here for explicit stripping before mapping to int
        input_integers = [int(x.strip()) for x in input_list_str]
        
        # Assign to variables
        var1, var2, var3, *remaining_vars = input_integers
        
        print(f"\nFirst Input (var1): {var1}, Type: {type(var1).__name__}")
        print(f"Second Input (var2): {var2}, Type: {type(var2).__name__}")
        print(f"Third Input (var3): {var3}, Type: {type(var3).__name__}")
        print(f"Remaining Inputs (*remaining_vars): {remaining_vars}, Type: {type(remaining_vars).__name__}")
        
    except ValueError:
        print("\nInvalid input. Please ensure all values are integers and separated by commas.")
    except Exception as e:
        print(f"\nAn error occurred during input: {e}")

if __name__ == "__main__":
    read_multiple_inputs_comma()
    
print("code executed by irfan(erp:0231bca207)")
