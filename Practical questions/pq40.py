# Q40. Write a python code to demonstrate try, except, else and finally.
def demonstrate_full_try(data, index):
    """
    Q40: Demonstrates all four blocks: try, except, else, and finally.
    """
    print(f"--- Q40: Demonstration of try, except, else, and finally (Accessing List Index {index}) ---")
    
    try:
        print("1. 'try' block: Attempting to access the list item...")
        # Attempt to access an index
        value = data[index]
        
    except IndexError as e:
        # Runs if an exception (IndexError) occurs
        print(f"2. 'except' block: Caught exception ({type(e).__name__}): Index {index} is out of range.")
        value = "Error"
        
    else:
        # Runs ONLY if the 'try' block succeeds
        print("3. 'else' block: Try succeeded. No exception was raised.")
        print(f"Value retrieved: {value}")
        
    finally:
        # Always runs, whether success or failure
        print("4. 'finally' block: Always running cleanup/final message.")
        
    print(f"5. Final state check: Value is {value}")
    print("Code execution continues.")

if __name__ == "__main__":
    my_list = [10, 20, 30]
    print(f"List: {my_list}")
    
    # Case 1: Success (try -> else -> finally)
    demonstrate_full_try(my_list, 1)
    
    print("\n" + "="*50 + "\n")
    
    # Case 2: Failure (try -> except -> finally)
    demonstrate_full_try(my_list, 5)
    
print("code executed by irfan(erp:0231bca207)")
