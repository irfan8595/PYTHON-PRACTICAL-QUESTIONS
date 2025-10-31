# Q17. Write python code to check whether the given number is prime or not.
import math

def is_prime(n: int) -> bool:
    """
    Q17: Checks if a given number is a prime number.
    A prime number is a natural number greater than 1 that has no positive 
    divisors other than 1 and itself.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True # 2 and 3 are prime
    
    # Check if divisible by 2 or 3
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # Check for factors starting from 5 (optimization: 6k +/- 1)
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
        
    return True

if __name__ == "__main__":
    print("--- Q17: Prime Number Check ---")

    # Test cases
    num1 = 17
    print(f"Is {num1} a prime number? {is_prime(num1)}")
    num2 = 15
    print(f"Is {num2} a prime number? {is_prime(num2)}")
    num3 = 2
    print(f"Is {num3} a prime number? {is_prime(num3)}")
    num4 = 1
    print(f"Is {num4} a prime number? {is_prime(num4)}")

print("code executed by irfan(erp:0231bca207)")