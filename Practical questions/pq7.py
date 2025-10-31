# Q7. Write python code to demonstrate datatypes and variables.

# 1. Numeric Types
integer_var = 100         # int (Integer)
float_var = 10.5          # float (Floating point number)
complex_var = 1 + 2j      # complex (Complex number)

print("--- Numeric Types ---")
print(f"integer_var: {integer_var} (Type: {type(integer_var)})")
print(f"float_var: {float_var} (Type: {type(float_var)})")
print(f"complex_var: {complex_var} (Type: {type(complex_var)})")

# 2. Sequence Types
string_var = "Python Practice"    # str (String)
list_var = [1, 'two', 3.0]        # list (Ordered, mutable collection)
tuple_var = (10, 20, 30)          # tuple (Ordered, immutable collection)

print("\n--- Sequence Types ---")
print(f"string_var: {string_var} (Type: {type(string_var)})")
print(f"list_var: {list_var} (Type: {type(list_var)})")
print(f"tuple_var: {tuple_var} (Type: {type(tuple_var)})")

# 3. Mapping Type
dict_var = {'name': 'Irfan', 'erp': '0231BCA207'} # dict (Key-value pairs)

print("\n--- Mapping Type ---")
print(f"dict_var: {dict_var} (Type: {type(dict_var)})")

# 4. Set Types
set_var = {1, 2, 3, 2}            # set (Unordered collection of unique items)
frozenset_var = frozenset([4, 5]) # frozenset (Immutable set)

print("\n--- Set Types ---")
print(f"set_var: {set_var} (Type: {type(set_var)})")
print(f"frozenset_var: {frozenset_var} (Type: {type(frozenset_var)})")

# 5. Boolean Type
boolean_var = True                # bool (Boolean, True or False)

print("\n--- Boolean Type ---")
print(f"boolean_var: {boolean_var} (Type: {type(boolean_var)})")

print("code executed by irfan (erp 0231BCA207)")