# Q43. Write python code to demonstrate slicing of the list. 
def demonstrate_list_slicing():
    """
    Q43: Demonstrates list slicing using the format list[start:stop:step].
    """
    print("--- Q43: Demonstration of List Slicing ---")
    
    # Define a list of numbers 10 through 100
    numbers = list(range(10, 101, 10))
    print(f"Original List: {numbers}")
    
    # Slicing Format: list[start:stop:step]
    
    # 1. Basic Slice (start:stop - exclusive stop index)
    slice1 = numbers[2:7] # Elements from index 2 up to (but not including) index 7
    print(f"\n1. Basic slice (2:7): {slice1} (30, 40, 50, 60, 70)")
    
    # 2. Slice from start (omitting start index)
    slice2 = numbers[:5] # Elements from the beginning up to index 5 (exclusive)
    print(f"2. Slice from start (:5): {slice2} (10, 20, 30, 40, 50)")
    
    # 3. Slice to end (omitting stop index)
    slice3 = numbers[6:] # Elements from index 6 until the end
    print(f"3. Slice to end (6:): {slice3} (70, 80, 90, 100)")
    
    # 4. Full copy of the list
    slice4 = numbers[:] 
    print(f"4. Full copy ([:]): {slice4}")
    
    # 5. Slicing with a negative index (starting from the end)
    slice5 = numbers[-4:-1] # Starts at 4th from the end, ends at 1st from the end (exclusive)
    print(f"5. Negative index (-4:-1): {slice5} (70, 80, 90)")
    
    # 6. Slicing with step (every 2nd element)
    slice6 = numbers[::2] # Start to end, step size 2
    print(f"6. Slicing with step (::2): {slice6} (10, 30, 50, 70, 90)")
    
    # 7. Reverse the list (step of -1)
    slice7 = numbers[::-1] 
    print(f"7. Reverse the list ([::-1]): {slice7}")

if __name__ == "__main__":
    demonstrate_list_slicing()
    
print("code executed by irfan(erp:0231bca207)")
