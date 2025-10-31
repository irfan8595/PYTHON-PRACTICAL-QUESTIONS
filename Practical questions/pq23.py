# Q23. Write python code to demonstrate list comprehensions.
def demonstrate_list_comprehensions():
    print("--- Q23: Demonstration of List Comprehensions ---")
    
    # 1. Basic List Comprehension (Mapping)
    # Syntax: [expression for item in iterable]
    squares = [x * x for x in range(10)]
    print("\n1. Basic (Mapping) - Squares of 0-9:")
    print(f"Result: {squares}")
    
    # 2. List Comprehension with Conditional (Filtering)
    # Syntax: [expression for item in iterable if condition]
    even_numbers = [y for y in range(21) if y % 2 == 0]
    print("\n2. With Conditional (Filtering) - Even numbers from 0-20:")
    print(f"Result: {even_numbers}")
    
    # 3. List Comprehension with both Mapping and Filtering
    # Create a list of cubes of odd numbers from 1 to 10
    cubes_of_odds = [z ** 3 for z in range(1, 11) if z % 2 != 0]
    print("\n3. Mapping and Filtering - Cubes of odd numbers (1-10):")
    print(f"Result: {cubes_of_odds}")
    
    # 4. Nested List Comprehension (Flattening a list of lists)
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [item for row in matrix for item in row]
    print("\n4. Nested Comprehension - Flattening a 2D matrix:")
    print(f"Original Matrix: {matrix}")
    print(f"Flattened List:  {flattened}")


if __name__ == "__main__":
    demonstrate_list_comprehensions()
    
print("code executed by irfan(erp:0231bca207)")
