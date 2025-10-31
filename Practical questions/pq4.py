# Q4. Write python code to demonstrate indentation.

# Indentation (4 spaces, standard) defines blocks of code in Python.

def calculate_sum(a, b):
    # This line belongs to the function block (4 spaces of indentation)
    total = a + b 
    # This line also belongs to the function block
    return total

def check_condition(value):
    print(f"Checking value: {value}")
    
    if value > 10:
        # This line belongs to the 'if' block (8 spaces of indentation)
        result = "Value is greater than 10"
    else:
        # This line belongs to the 'else' block (8 spaces of indentation)
        result = "Value is 10 or less"
        
    # This line belongs back to the function block (4 spaces of indentation)
    return result

print(f"Sum of 5 and 7: {calculate_sum(5, 7)}")
print(check_condition(15))
print(check_condition(8))

print("code executed by irfan (erp 0231BCA207)")