# Q22. Write python code to demonstrate nested for loop statement.
def demonstrate_nested_for_loop(size=5):
    print("--- Q22: Demonstration of Nested 'for' Loops (Multiplication Table) ---")
    
    # Print header row
    header = "   |".join(f"{h:3}" for h in range(1, size + 1))
    print("    | " + header)
    print("-" * (size * 5 + 5))
    
    # Outer loop for rows (multiplicands)
    for i in range(1, size + 1):
        row_output = f"{i:2} |" # Start of row (multiplicand)
        
        # Inner loop for columns (multipliers)
        for j in range(1, size + 1):
            product = i * j
            # Format the output for consistent column width
            row_output += f" {product:3} " 
            
        print(row_output)
        
    print(f"\nExample: A {size}x{size} multiplication table was generated.")

if __name__ == "__main__":
    demonstrate_nested_for_loop(5)
    
print("code executed by irfan(erp:0231bca207)")

