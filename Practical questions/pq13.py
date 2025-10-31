# Q13. Write python code to calculate your age on given date.
from datetime import date, datetime

def calculate_age(birth_date, target_date):
    """Calculates age in years based on two date objects."""
    # Check if the target date is before the birth date
    if target_date < birth_date:
        return 0, "Target date is before birth date."
    
    # Calculate difference in years
    age_years = target_date.year - birth_date.year

    # Check if the birthday has occurred yet this year on the target date
    # Subtract 1 if the target date month/day is before the birth date month/day
    if (target_date.month, target_date.day) < (birth_date.month, birth_date.day):
        age_years -= 1

    return age_years, ""

# --- Input Section ---
def get_date_input(prompt):
    """Helper function to get valid date input."""
    while True:
        try:
            date_str = input(prompt)
            # Parse date in YYYY-MM-DD format
            return datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2000-01-15).")

print("--- Age Calculation ---")
birth_date = get_date_input("Enter your Birth Date (YYYY-MM-DD): ")
target_date = get_date_input("Enter Target Date to calculate age (YYYY-MM-DD): ")

# --- Calculation and Output ---
age, message = calculate_age(birth_date, target_date)

print("\n--- Results ---")
print(f"Birth Date: {birth_date}")
print(f"Target Date: {target_date}")

if message:
    print(message)
else:
    print(f"Your age on {target_date} was {age} years.")

print("code executed by irfan (erp 0231BCA207)")