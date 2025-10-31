# Q45. Write python code to create and access tuples.
def demonstrate_tuples():
    """
    Q45: Demonstrates the creation and accessing of tuples. 
    Tuples are immutable (cannot be changed after creation).
    """
    print("--- Q45: Tuple Creation and Access ---")
    
    # 1. Creation: Tuples are created using parentheses ()
    my_tuple = (101, "Irfan", 85.5, [1, 2])
    print(f"1. Initial Tuple: {my_tuple}")
    print(f"   Type: {type(my_tuple).__name__}")
    
    # Note: Parentheses are often optional when defining, but recommended for clarity
    single_item_tuple = 50, # Needs a trailing comma to be recognized as a tuple
    print(f"   Single item tuple (50,): {single_item_tuple}, Type: {type(single_item_tuple).__name__}")
    
    # 2. Accessing (Indexing): Tuples are zero-indexed, just like lists
    print(f"\n2. Accessing elements:")
    print(f"   Element at index 0: {my_tuple[0]}")
    print(f"   Last element (negative index): {my_tuple[-1]}")
    
    # 3. Accessing (Slicing): Slicing works the same way as with lists
    slice_tuple = my_tuple[1:3]
    print(f"   Slicing (1:3): {slice_tuple}")
    
    # 4. Unpacking: Assigning tuple elements to multiple variables
    id_num, name, score, _ = my_tuple
    print(f"\n3. Tuple Unpacking:")
    print(f"   ID: {id_num}, Name: {name}, Score: {score}")
    
    # 5. Immutability Demonstration (Attempting to modify a tuple element will cause an error)
    print("\n4. Immutability Check:")
    try:
        # This line is commented out because it would raise a TypeError
        # my_tuple[0] = 200 
        print("   Attempting to change my_tuple[0] would result in a TypeError.")
        
        # However, mutable items inside the tuple *can* be modified (e.g., the list at index 3)
        print(f"   Mutable item before change: {my_tuple[3]}")
        my_tuple[3].append(3)
        print(f"   Tuple after modifying internal list: {my_tuple} (The tuple reference didn't change)")
        
    except TypeError as e:
        print(f"   Caught Expected Error: {e}")

if __name__ == "__main__":
    demonstrate_tuples()
    
print("code executed by irfan(erp:0231bca207)")
