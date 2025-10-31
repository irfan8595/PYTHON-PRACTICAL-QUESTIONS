# Q6. Write python code to demonstrate input method.

# 1. Basic input (always returns a string)
name = input("Enter your name: ")
print(f"Hello, {name}!")

# 2. Input requiring type casting (for numbers)
try:
    age_str = input("Enter your age: ")
    # Convert the input string to an integer
    age = int(age_str)
    
    birth_year = 2024 - age
    print(f"You entered age {age}, which is a {type(age)}.")
    print(f"You were likely born in {birth_year}.")

except ValueError:
    print("Invalid input for age. Please enter a valid whole number.")

print("code executed by irfan (erp 0231BCA207)")