# Q20. Write python code to print all the perfect numbers from 1-2025. Also print the total count.
import math

def is_perfect(n: int) -> bool:
    """
    Helper: Checks if a given number is a perfect number.
    A perfect number is equal to the sum of its proper positive divisors 
    (divisors excluding the number itself).
    """
    if n <= 1:
        return False
    
    sum_of_divisors = 1 # Start with 1 as every number is divisible by 1
    
    # Check divisors up to the square root of n
    limit = int(math.sqrt(n))
    for i in range(2, limit + 1):
        if n % i == 0:
            sum_of_divisors += i
            # Add the pair divisor (n // i), but only if it's not the square root
            if i != (n // i):
                sum_of_divisors += (n // i)
    
    return sum_of_divisors == n

def find_perfect_numbers_in_range(start: int, end: int):
    """
    Q20: Prints all the perfect numbers from a start to an end number (inclusive).
    Also prints the total count.
    """
    print(f"--- Q20: All Perfect Numbers from {start} to {end} ---")
    perfect_numbers = []
    
    for number in range(start, end + 1):
        if is_perfect(number):
            perfect_numbers.append(number)
            
    print(f"Perfect Numbers: {perfect_numbers}")
    print(f"Total Count: {len(perfect_numbers)}")

if __name__ == "__main__":
    # Required range: 1-2025
    # The perfect numbers in this range are 6, 28, and 496.
    find_perfect_numbers_in_range(1, 2025)

print("code executed by irfan(erp:0231bca207)")