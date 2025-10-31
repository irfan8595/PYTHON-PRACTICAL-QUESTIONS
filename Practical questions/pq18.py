# Q18. Write python code to print all prime, all perfect and all Armstrong number in a given range.
import math

def is_armstrong(n: int) -> bool:
    """Helper: Checks if a number is an Armstrong number."""
    if n < 0: return False
    n_str = str(n)
    num_digits = len(n_str)
    sum_of_powers = sum(int(digit) ** num_digits for digit in n_str)
    return sum_of_powers == n

def is_prime(n: int) -> bool:
    """Helper: Checks if a number is prime."""
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def is_perfect(n: int) -> bool:
    """Helper: Checks if a number is perfect."""
    if n <= 1: return False
    sum_of_divisors = 1
    limit = int(math.sqrt(n))
    for i in range(2, limit + 1):
        if n % i == 0:
            sum_of_divisors += i
            if i != (n // i):
                sum_of_divisors += (n // i)
    return sum_of_divisors == n

def find_all_properties_in_range(start: int, end: int):
    """
    Q18: Prints all prime, perfect, and Armstrong numbers within a specified range.
    """
    print(f"--- Q18: Prime, Perfect, and Armstrong Numbers in Range {start} to {end} ---")
    
    primes = []
    perfects = []
    armstrongs = []
    
    for number in range(start, end + 1):
        # Check for prime
        if is_prime(number):
            primes.append(number)
            
        # Check for perfect
        if is_perfect(number):
            perfects.append(number)
            
        # Check for armstrong
        if is_armstrong(number):
            armstrongs.append(number)
            
    print(f"Prime Numbers: {primes}")
    print(f"Perfect Numbers: {perfects}")
    print(f"Armstrong Numbers: {armstrongs}")

if __name__ == "__main__":
    # Using a small, manageable range for demonstration (1-1000)
    find_all_properties_in_range(1, 1000) 

print("code executed by irfan(erp:0231bca207)")