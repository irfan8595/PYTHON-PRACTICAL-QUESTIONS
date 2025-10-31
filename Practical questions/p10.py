# Q10. Write a python code to swap value of two variables using all possible ways.

a = 5
b = 10
print(f"Initial values: a = {a}, b = {b}")

# --- Method 1: Using a temporary variable (Traditional way) ---
print("\nMethod 1: Using a temporary variable")
a1, b1 = a, b
temp = a1
a1 = b1
b1 = temp
print(f"After swap: a1 = {a1}, b1 = {b1}")


# --- Method 2: Using Python's Tuple Packing/Unpacking (The Pythonic Way) ---
print("\nMethod 2: Pythonic Tuple Swap")
a2, b2 = a, b
a2, b2 = b2, a2
print(f"After swap: a2 = {a2}, b2 = {b2}")


# --- Method 3: Using Arithmetic Operations (Only works for numbers) ---
print("\nMethod 3: Using Arithmetic Operations")
# Must ensure a and b are numbers
a3, b3 = a, b
a3 = a3 + b3 # a3 now holds the sum (15)
b3 = a3 - b3 # b3 now holds the original value of a (15 - 10 = 5)
a3 = a3 - b3 # a3 now holds the original value of b (15 - 5 = 10)
print(f"After swap: a3 = {a3}, b3 = {b3}")


# --- Method 4: Using XOR Bitwise Operator (Efficient for integers) ---
print("\nMethod 4: Using XOR Bitwise Operator")
a4, b4 = a, b
a4 = a4 ^ b4
b4 = a4 ^ b4
a4 = a4 ^ b4
print(f"After swap: a4 = {a4}, b4 = {b4}")


print("code executed by irfan (erp 0231BCA207)")