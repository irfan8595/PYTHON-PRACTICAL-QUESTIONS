# Q44. Write python code to use list comprehensions.
def demonstrate_list_comprehensions():
    """
    Q44: Demonstrates list comprehensions as a concise way to create lists.
    Format: [expression for item in iterable if condition]
    """
    print("--- Q44: Demonstration of List Comprehensions ---")
    
    # Initial list
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Initial List: {numbers}")
    
    # 1. Simple transformation (squaring all numbers)
    # Equivalent to: squares = [] ; for x in numbers: squares.append(x * x)
    squares = [x * x for x in numbers]
    print(f"\n1. Squares of all numbers: {squares}")
    
    # 2. Transformation with a condition (getting squares of only even numbers)
    # Equivalent to: evens = [] ; for x in numbers: if x % 2 == 0: evens.append(x * x)
    even_squares = [x * x for x in numbers if x % 2 == 0]
    print(f"2. Squares of even numbers: {even_squares}")
    
    # 3. Generating a list of strings (using a condition on strings)
    words = ["apple", "banana", "kiwi", "grape", "orange"]
    long_words = [word.upper() for word in words if len(word) > 5]
    print(f"3. Long words (len > 5) in uppercase: {long_words}")
    
    # 4. Nested comprehension (flattening a 2D list)
    matrix = [[1, 2], [3, 4], [5, 6]]
    flat_list = [num for row in matrix for num in row]
    print(f"4. Flattening a 2D matrix {matrix}: {flat_list}")

if __name__ == "__main__":
    demonstrate_list_comprehensions()
    
print("code executed by irfan(erp:0231bca207)")
