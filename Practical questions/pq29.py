# Q29. WAP in python to print last digit of a given integer number.
def print_last_digit():
    """
    Q29: Calculates and prints the last digit of an integer using the modulo operator (%).
    """
    print("--- Q29: Print Last Digit of an Integer ---")
    
    try:
        num = int(input("Enter an integer number: "))
        
        # Use the modulo operator to get the remainder when divided by 10.
        # This works correctly for both positive and negative integers.
        last_digit = abs(num) % 10
        
        print(f"\nThe number entered is: {num}")
        print(f"The last digit of the number is: {last_digit}")
        
    except ValueError:
        print("\nInvalid input. Please enter a valid integer.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    print_last_digit()
    
print("code executed by irfan(erp:0231bca207)")
