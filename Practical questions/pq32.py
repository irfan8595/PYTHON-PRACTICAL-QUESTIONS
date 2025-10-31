# Q32. Write a python code to demonstrate while loop.
def demonstrate_while_loop():
    print("--- Q32: Demonstration of 'while' loop (Simple Countdown) ---")
    
    count = 5
    print("Starting countdown from 5:")
    
    # The 'while' loop executes repeatedly as long as the condition (count > 0) is True.
    while count > 0:
        print(f"Countdown: {count}")
        # The counter must be updated to ensure the loop eventually terminates
        count -= 1 
        
    print("Lift off! (Loop finished when count reached 0)")

if __name__ == "__main__":
    demonstrate_while_loop()
    
print("code executed by irfan(erp:0231bca207)")
