# Q35. Write a python code to demonstrate break statement with for loop.
def demonstrate_break_for():
    print("--- Q35: Demonstration of 'break' with 'for' loop (Searching for a value) ---")
    
    items = ["A", "B", "C", "D", "Target", "E", "F"]
    target = "Target"
    
    print(f"Searching for '{target}' in the list: {items}")
    
    for item in items:
        print(f"Checking item: {item}...")
        
        # Check for the target item
        if item == target:
            print(f"Found '{target}'! Stopping search.")
            # The 'break' statement immediately terminates the innermost loop, saving processing time.
            break 
        
    # The code execution continues here after the loop is terminated

if __name__ == "__main__":
    demonstrate_break_for()
    
print("code executed by irfan(erp:0231bca207)")
