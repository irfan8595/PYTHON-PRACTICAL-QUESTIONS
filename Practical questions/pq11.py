# Q11. Write python code to swap value of three variables using all possible ways.

x = 10
y = 20
z = 30
print(f"Initial values: x={x}, y={y}, z={z}")

# --- Method 1: Using a temporary variable (Traditional/Explicit shift) ---
# Goal: x -> y, y -> z, z -> x
print("\nMethod 1: Using a temporary variable (x, y, z becomes z, x, y)")
x1, y1, z1 = x, y, z
temp = x1  # Store original x
x1 = z1    # x gets z's value (30)
z1 = y1    # z gets y's value (20)
y1 = temp  # y gets original x's value (10)
print(f"After shift: x1={x1}, y1={y1}, z1={z1}")

# --- Method 2: Pythonic Tuple Packing/Unpacking ---
# Goal: x, y, z becomes y, z, x
print("\nMethod 2: Pythonic Tuple Swap (x, y, z becomes y, z, x)")
x2, y2, z2 = x, y, z
# The right side creates a tuple (y2, z2, x2) and unpacks it to the variables on the left
x2, y2, z2 = y2, z2, x2
print(f"After shift: x2={x2}, y2={y2}, z2={z2}")

print("code executed by irfan (erp 0231BCA207)")