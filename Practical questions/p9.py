# Q9. Write python code to demonstrate some of core objects and functions.

# Core Objects (Examples of built-in data structures)
my_string = "python programming"
my_list = [10, 20, 30, 40]
my_dictionary = {'A': 1, 'B': 2, 'C': 3}
my_number = 100

print("--- Core Objects ---")
print(f"String object: {my_string}")
print(f"List object: {my_list}")
print(f"Dictionary object: {my_dictionary}")
print(f"Integer object: {my_number}")

# Core Functions (Examples of built-in functions)
print("\n--- Core Functions ---")

# 1. len() - returns the length (number of items) of an object
print(f"Length of string '{my_string}': {len(my_string)}")
print(f"Length of list {my_list}: {len(my_list)}")

# 2. type() - returns the type of an object
print(f"Type of my_dictionary: {type(my_dictionary)}")

# 3. id() - returns the unique identity of an object
print(f"ID of my_number: {id(my_number)}")

# 4. print() - outputs data to the console (used extensively here)
print("Using print() with custom separator:", 1, 2, 3, sep=' -- ')

# 5. range() - generates a sequence of numbers
print("Using range() in a loop:")
for i in range(3): # Generates 0, 1, 2
    print(f"Loop iteration: {i}")

# 6. sum(), min(), max() - aggregation functions
print(f"Sum of {my_list}: {sum(my_list)}")
print(f"Minimum in {my_list}: {min(my_list)}")

# 7. abs() - absolute value
print(f"Absolute value of -15: {abs(-15)}")

print("code executed by irfan (erp 0231BCA207)")