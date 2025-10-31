# Q14. Write python code to check whether given year is Leap year or not.

def is_leap_year(year):
    """
    Checks if a given year is a leap year based on the Gregorian calendar rules:
    1. It must be divisible by 4.
    2. However, if it is divisible by 100, it must also be divisible by 400.
    """
    if (year % 400 == 0):
        # Rule 2: Divisible by 400 (e.g., 2000, 2400)
        return True
    elif (year % 100 == 0):
        # Rule 2 exception: Divisible by 100 but not 400 (e.g., 1900, 2100)
        return False
    elif (year % 4 == 0):
        # Rule 1: Divisible by 4 but not 100 (e.g., 2004, 2024)
        return True
    else:
        # Not divisible by 4 (e.g., 2023, 2025)
        return False

# --- Input and Test ---
try:
    year_input = input("Enter a year to check (e.g., 2024, 1900, 2000): ")
    year = int(year_input)

    if is_leap_year(year):
        print(f"The year {year} is a Leap Year.")
    else:
        print(f"The year {year} is not a Leap Year.")

except ValueError:
    print("Invalid input. Please enter a valid integer for the year.")

print("code executed by irfan (erp 0231BCA207)")
