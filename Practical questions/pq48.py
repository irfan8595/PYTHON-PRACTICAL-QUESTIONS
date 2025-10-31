# Q48. Python code to create and modify a dictionary.
def demonstrate_dict_creation_modification():
    """
    Q48: Demonstrates how to create a dictionary and modify it by adding or updating key-value pairs.
    """
    print("--- Q48: Dictionary Creation and Modification ---")
    
    # 1. Creation: Dictionaries are created using curly braces {} with key: value pairs
    user_profile = {
        "name": "Irfan",
        "erp": "0231bca207",
        "city": "Mumbai",
        "age": 21
    }
    print(f"1. Initial Dictionary:\n   {user_profile}")
    
    # 2. Updating an existing value
    # If the key already exists, the value is overwritten
    user_profile["age"] = 22
    print(f"\n2. After updating 'age':\n   {user_profile}")
    
    # 3. Adding a new key-value pair
    # If the key does not exist, a new key-value pair is added
    user_profile["email"] = "irfan.erp@example.com"
    print(f"\n3. After adding new key 'email':\n   {user_profile}")
    
    # 4. Using the update() method to add multiple pairs
    user_profile.update({"profession": "Student", "active": True})
    print(f"\n4. After using .update() for multiple keys:\n   {user_profile}")
    
    # 5. Using the update() method to update and add simultaneously
    user_profile.update({"age": 23, "new_field": "test"})
    print(f"\n5. After using .update() to modify 'age' and add 'new_field':\n   {user_profile}")

if __name__ == "__main__":
    demonstrate_dict_creation_modification()
    
print("code executed by irfan(erp:0231bca207)")
