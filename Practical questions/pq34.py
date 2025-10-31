# Q34. Write a python code to demonstrate continue statement with while loop.
def demonstrate_continue_while():
    print("--- Q34: Demonstration of 'continue' with 'while' loop (Skipping a specific value) ---")
    
    count = 0
    target_skip = 3
    print(f"Counting from 1 to 5, skipping the number {target_skip}:")
    
    while count < 5:
        count += 1 # Increment count at the start
        
        # If the condition is met, 'continue' skips the rest of the current iteration
        if count == target_skip:
            print(f"Encountered {target_skip}. Skipping print.")
            continue # Jumps directly back to the 'while count < 5' condition check
        
        # This print line is bypassed when count is 3
        print(f"Current count: {count}")
        
    print("Loop finished.")

if __name__ == "__main__":
    demonstrate_continue_while()
    
print("code executed by irfan(erp:0231bca207)")
