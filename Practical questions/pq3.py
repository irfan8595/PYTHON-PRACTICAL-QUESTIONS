# Q3. Write python code to demonstrate Keywords.
import keyword

# 1. Print all Python keywords
print("--- All Python Keywords ---")
print(keyword.kwlist)

# 2. Demonstrate common keywords in use
print("\n--- Demonstration of 'if', 'else', 'def', 'return', 'for', 'in' ---")

# 'def' and 'return'
def check_positive(number):
    # 'if' and 'else'
    if number > 0:
        return "Positive"
    else:
        return "Non-Positive"

print(f"Checking 5: {check_positive(5)}")
print(f"Checking -2: {check_positive(-2)}")

# 'for' and 'in'
print("Looping (for/in):")
my_list = [1, 2, 3]
for item in my_list:
    print(f"Current item: {item}")

# 'None' keyword
data = None
if data is None:
    print("The variable 'data' holds the None value.")

print("code executed by irfan (erp 0231BCA207)")