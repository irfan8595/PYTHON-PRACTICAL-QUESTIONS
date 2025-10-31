# Q19. Write python code to print all the leap years from year 1-2025. Also print the total count. 
def find_leap_years(start_year: int, end_year: int):
    """
    Q19: Prints all the leap years from a start year to an end year (inclusive).
    Also prints the total count.
    
    A year is a leap year if:
    1. It is divisible by 4 AND
    2. (It is NOT divisible by 100 OR It IS divisible by 400)
    """
    print(f"--- Q19: All Leap Years from {start_year} to {end_year} ---")
    leap_years = []
    
    for year in range(start_year, end_year + 1):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            leap_years.append(year)
            
    print(f"Leap Years: {leap_years}")
    print(f"Total Count: {len(leap_years)}")

if __name__ == "__main__":
    # Required range: 1-2025
    find_leap_years(1, 2025)

print("code executed by irfan(erp:0231bca207)")