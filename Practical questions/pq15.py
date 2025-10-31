# Q15. Write python code to check whether the given number is perfect number or not.

def is_perfect_number(n):
    """
    Checks if a positive integer 'n' is a perfect number.
    A perfect number is equal to the sum of its proper positive divisors (excluding itself).
    Examples: 6 (1+2+3), 28 (1+2+4+7+14)
    """
    if n <= 1:
        # Perfect numbers must be positive integers greater than 1
        return False

    sum_of_divisors = 0
    # Iterate from 1 up to (but not including) n
    for i in range(1, n):
        if n % i == 0:
            # i is a proper divisor
            sum_of_divisors += i

    # If the sum of the proper divisors equals the number itself, it is perfect.
    return sum_of_divisors == n

# --- Input and Test ---
try:
    number_input = input("Enter a positive integer (e.g., 6, 28, 12): ")
    number = int(number_input)
    
    if number > 0:
        if is_perfect_number(number):
            print(f"The number {number} is a Perfect Number.")
        else:
            print(f"The number {number} is NOT a perfect number.")
    else:
        print("Please enter a positive integer.")

except ValueError:
    print("Invalid input. Please enter a valid integer.")

print("code executed by irfan (erp 0231BCA207)")