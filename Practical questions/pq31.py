# Q31. Write a python code to demonstrate continue statement with for loop.
def demonstrate_continue_for():
    print("--- Q31: Demonstration of 'continue' with 'for' loop (Skipping Multiples of 3) ---")
    
    print("Numbers from 1 to 10, skipping multiples of 3:")
    
    for i in range(1, 11):
        # The 'continue' statement immediately jumps to the next iteration of the loop, 
        # bypassing the rest of the code block in the current iteration.
        if i % 3 == 0:
            print(f"Skipping {i} (Multiple of 3)")
            continue
        
        # This line only executes if the 'continue' was NOT triggered
        print(f"Processing number: {i}")

if __name__ == "__main__":
    demonstrate_continue_for()
    
print("code executed by irfan(erp:0231bca207)")
