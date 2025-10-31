# Q16. Write python code to check whether the given number is Armstrong number or not.
import math

def is_armstrong(n: int) -> bool:
    """
    Q16: Checks if a given number is an Armstrong number.
    An Armstrong number is equal to the sum of its own digits raised to the 
    power of the number of digits.
    """
    if n < 0:
        return False
    
    # Convert number to string to easily get digits and count the length
    n_str = str(n)
    num_digits = len(n_str)
    
    sum_of_powers = 0
    
    # Iterate through each digit
    for digit_char in n_str:
        digit = int(digit_char)
        sum_of_powers += digit ** num_digits
        
    return sum_of_powers == n

if __name__ == "__main__":
    print("--- Q16: Armstrong Number Check ---")
    
    # Test case 1: Armstrong number
    num1 = 153
    print(f"Is {num1} an Armstrong number? {is_armstrong(num1)}")

    # Test case 2: Not an Armstrong number
    num2 = 121
    print(f"Is {num2} an Armstrong number? {is_armstrong(num2)}")

    # Test case 3: 4-digit Armstrong number
    num3 = 8208
    print(f"Is {num3} an Armstrong number? {is_armstrong(num3)}")

print("code executed by irfan(erp:0231bca207)")