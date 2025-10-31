# Q12. Write python code to input name, class, roll no, age and print using formatted print method.

def get_student_info():
    """Prompts the user for student details and returns them."""
    print("--- Enter Student Details ---")
    
    # Input Name (String)
    name = input("Enter Name: ")
    
    # Input Class (String or Int, keep as string for simplicity)
    class_name = input("Enter Class: ")
    
    # Input Roll No (Expect an integer, handle potential error)
    try:
        roll_no = int(input("Enter Roll No: "))
    except ValueError:
        roll_no = "INVALID"
        print("Roll No must be a number.")
        
    # Input Age (Expect an integer, handle potential error)
    try:
        age = int(input("Enter Age: "))
    except ValueError:
        age = "INVALID"
        print("Age must be a number.")
    
    return name, class_name, roll_no, age

# Get the data
name, class_name, roll_no, age = get_student_info()

# Print using formatted print method (f-strings)
print("\n--- Student Summary ---")
print(f"| {'Field':<10} | {'Value':<20} |")
print(f"| {'-'*10} | {'-'*20} |")
print(f"| {'Name':<10} | {name:<20} |")
print(f"| {'Class':<10} | {class_name:<20} |")
print(f"| {'Roll No':<10} | {roll_no:<20} |")
print(f"| {'Age':<10} | {age:<20} |")

print("code executed by irfan (erp 0231BCA207)")