# Q8. Write python code to demonstrate binary datatypes.

# Python's core binary types are bytes, bytearray, and memoryview.

# 1. bytes (Immutable sequence of bytes)
print("--- 1. bytes ---")
# Create bytes from a string (must specify encoding)
string_data = "Hello Irfan"
bytes_from_string = string_data.encode('utf-8')
print(f"String: {string_data}")
print(f"bytes object: {bytes_from_string} (Type: {type(bytes_from_string)})")

# Create bytes from a list of integers (0 to 255)
bytes_from_list = bytes([72, 101, 108, 108, 111]) # ASCII for 'Hello'
print(f"bytes from list: {bytes_from_list}")
print(f"Accessing an element (returns an int): {bytes_from_list[0]}")

# 2. bytearray (Mutable sequence of bytes)
print("\n--- 2. bytearray ---")
byte_arr = bytearray(bytes_from_string)
print(f"Initial bytearray: {byte_arr} (Type: {type(byte_arr)})")

# bytearray is mutable - we can change elements
# Change 'H' (index 0) to 'J' (ASCII 74)
byte_arr[0] = 74 
print(f"Modified bytearray: {byte_arr}")
print(f"Decode back to string: {byte_arr.decode('utf-8')}")

# 3. memoryview (Provides a memory-efficient view into other binary objects)
print("\n--- 3. memoryview ---")
# Create a memoryview of the bytearray
mem_view = memoryview(byte_arr)
print(f"memoryview object: {mem_view} (Type: {type(mem_view)})")

# Accessing a slice without copying the underlying data
print(f"Slice of memoryview: {mem_view[1:5].tobytes()}")

print("code executed by irfan (erp 0231BCA207)")