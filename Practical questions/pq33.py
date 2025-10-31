# Q33. Write a python code to demonstrate while string.
def demonstrate_while_string():
    """
    Q33: Demonstrates using a while loop to iterate over characters in a string 
    using an explicit index.
    """
    print("--- Q33: Demonstration of 'while' loop processing a string ---")
    
    text = "PYTHON"
    index = 0
    length = len(text)
    
    print(f"String to process: '{text}'")
    
    # Loop continues as long as the index is within the string bounds
    while index < length:
        char = text[index]
        print(f"Character at index {index}: {char}")
        index += 1 # Crucial step to move to the next character and avoid an infinite loop

if __name__ == "__main__":
    demonstrate_while_string()
    
print("code executed by irfan(erp:0231bca207)")
