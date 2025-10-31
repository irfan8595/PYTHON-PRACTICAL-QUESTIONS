# Q50. Write python code to iterate through dictionary item.
def demonstrate_dict_iteration():
    """
    Q50: Demonstrates the three main ways to iterate over a dictionary:
    keys, values, and key-value pairs (items).
    """
    print("--- Q50: Dictionary Iteration ---")
    
    # Initial Dictionary
    student_record = {
        "Name": "Irfan",
        "ERP": "0231bca207",
        "Course": "BCA",
        "Score": 92.5
    }
    print(f"Student Record:\n   {student_record}")
    
    # 1. Iterate over Keys (Default iteration)
    print("\n1. Iterating over Keys (for key in dict):")
    for key in student_record:
        print(f"   Key: {key}")
        
    # 2. Iterate over Values (using .values())
    print("\n2. Iterating over Values (using .values()):")
    for value in student_record.values():
        print(f"   Value: {value}")
        
    # 3. Iterate over Key-Value Pairs (using .items())
    # This is the most common and useful method for accessing both simultaneously
    print("\n3. Iterating over Key-Value Pairs (using .items()):")
    for key, value in student_record.items():
        print(f"   {key:<8}: {value}")
        
    # 4. Iteration with Condition (Finding data types)
    print("\n4. Iterating with a Condition:")
    print("   Finding all non-string values:")
    for key, value in student_record.items():
        if not isinstance(value, str):
            print(f"   - {key} has value {value} (Type: {type(value).__name__})")

if __name__ == "__main__":
    demonstrate_dict_iteration()
    
print("code executed by irfan(erp:0231bca207)")
