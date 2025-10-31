# Q30. Write a python code to calculate income tax for the input income by adhering to the rules.
# ·	There is no tax on income till Rs. 250000;
# ·	5% on between Rs. 250001 to Rs. 500000;
# ·	10% on between Rs. 500001 to Rs. 1000000;
# ·	20% on between Rs. 1000001 to Rs. 2000000;
# ·	30% on between Rs. 2000001 to Rs. 3000000;
# ·	40% on above Rs. 3000001;

def calculate_income_tax(income: float) -> float:
    """
    Q30: Calculates income tax based on the provided progressive tax slabs.
    This uses the marginal tax system, where tax is only applied to the income 
    falling within each slab.
    """
    tax = 0.0
    
    # Define the slabs and rates: (lower_limit, upper_limit, rate)
    slabs = [
        (0,      250000, 0.00),
        (250001, 500000, 0.05),
        (500001, 1000000, 0.10),
        (1000001, 2000000, 0.20),
        (2000001, 3000000, 0.30),
    ]

    # Slab 1: 0 - 250000 (0% tax)
    if income <= 250000:
        return 0.0
    
    # Calculate tax for fixed slabs (250001 to 3000000)
    remaining_income = income
    
    for lower, upper, rate in slabs:
        if remaining_income > lower:
            # Calculate the taxable income for this specific slab
            taxable_in_slab = min(remaining_income, upper) - lower + 1
            
            # If the income exceeds the slab's lower limit, but is capped by the upper limit
            if taxable_in_slab > 0:
                # Calculate tax only on the amount that falls within the slab
                tax_on_slab = taxable_in_slab * rate
                tax += tax_on_slab
                
            # If income is higher than the current slab's upper limit, move to the next slab
            if remaining_income > upper:
                remaining_income -= (upper - lower + 1) # Reduce income by the slab width
            else:
                remaining_income = 0 # Income exhausted, stop calculation
                break
    
    # Slab 6: Above 3000001 (40% tax)
    if income > 3000000:
        taxable_amount_above = income - 3000000
        tax += taxable_amount_above * 0.40
        
    return tax

def run_tax_calculator():
    print("--- Q30: Income Tax Calculator ---")
    
    try:
        income_str = input("Enter your annual income (in Rs.): ")
        annual_income = float(income_str)
        
        if annual_income < 0:
            print("Income cannot be negative.")
            return

        total_tax = calculate_income_tax(annual_income)
        
        print(f"\nAnnual Income: Rs. {annual_income:,.2f}")
        print(f"Total Income Tax Payable: Rs. {total_tax:,.2f}")

    except ValueError:
        print("\nInvalid input. Please enter a numerical value for income.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


if __name__ == "__main__":
    # Test cases to demonstrate the logic:
    # 1. Below first slab (Rs. 250,000) -> Tax: 0
    # 2. End of second slab (Rs. 500,000) -> Tax: 5% of (500000 - 250000) = 12500
    # 3. Exactly 3000000
    # 4. Above 3000001
    
    print("\n--- Tax calculation test cases (without user input) ---")
    test_incomes = [200000, 500000, 1500000, 3500000]
    
    for income in test_incomes:
        tax_calculated = calculate_income_tax(income)
        print(f"Income: Rs. {income:,.2f} -> Tax: Rs. {tax_calculated:,.2f}")

    # Run the user-input prompt
    print("\n--- User Input Mode ---")
    run_tax_calculator()

print("code executed by irfan(erp:0231bca207)")
