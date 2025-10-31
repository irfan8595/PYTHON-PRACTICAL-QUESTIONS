# Q27. Write a python code to demonstrate multiple inputs, variable inputs and integer inputs in a list and separate them by spaces.
def read_list_input():
    """
    Q27: Demonstrates reading multiple integer inputs from a single line,
    separated by spaces, and storing them directly into a list of integers.
    """
    print("--- Q27: List of Space-Separated Integer Inputs ---")
    print("Enter multiple integers separated by spaces (e.g., 5 10 15 20 25):")
    
    try:
        # Read the line, split it by spaces, map to integers, and convert the map object to a list
        integer_list = list(map(int, input().split()))
        
        print(f"\nInput List: {integer_list}")
        print(f"List Type: {type(integer_list).__name__}")
        
        if integer_list:
            print(f"Elements are integers (e.g., first element type: {type(integer_list[0]).__name__})")
        else:
            print("The list is empty.")
            
    except ValueError:
        print("\nInvalid input. Please ensure all values are integers and separated by spaces.")
    except Exception as e:
        print(f"\nAn error occurred during input: {e}")

if __name__ == "__main__":
    read_list_input()
    
print("code executed by irfan(erp:0231bca207)")