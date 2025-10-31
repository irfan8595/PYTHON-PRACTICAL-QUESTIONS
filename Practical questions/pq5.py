# Q5. Write a python code to demonstrate various types of comments.

# 1. Single-line comment: Used for short explanations or notes.
# This entire line is ignored by the Python interpreter.
number = 10 # An inline comment explaining the variable's purpose

# 2. Multi-line comments (using docstrings/triple quotes): 
"""
This is a block of text enclosed in triple quotes (a common way to create 
multi-line comments or docstrings). 
It allows you to span multiple lines.
"""

def power_of_two(n):
    """
    Docstring example: This is the official way to document functions, 
    classes, and modules in Python, often read by tools.
    """
    return n * n

print(f"Power of 5: {power_of_two(5)}")
print(f"Function documentation: {power_of_two.__doc__}")

print("code executed by irfan (erp 0231BCA207)")