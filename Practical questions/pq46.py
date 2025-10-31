# Q46. Write python code to create and access nested tuples.
def demonstrate_nested_tuples():
    """
    Q46: Demonstrates the creation and access of nested tuples.
    A nested tuple is a tuple where at least one element is itself a tuple.
    """
    print("--- Q46: Nested Tuples Creation and Access ---")
    
    # 1. Creation: A tuple containing data and two other tuples (representing coordinates)
    employee_data = (
        "Irfan",                # Name
        "0231bca207",           # ERP ID
        (120000, "INR"),        # Salary (Amount, Currency)
        ((40.71, -74.00), "NYC") # Location (Latitude, Longitude), City
    )
    print(f"1. Nested Tuple created:\n   {employee_data}")
    
    # 2. Basic Accessing (Level 1)
    name = employee_data[0]
    location_tuple = employee_data[3]
    print(f"\n2. Basic Access:")
    print(f"   Name: {name}")
    print(f"   Location Tuple (Index 3): {location_tuple}")
    
    # 3. Accessing Nested Elements (Level 2)
    # Accessing the salary amount: Index 2 (Salary Tuple), Index 0 (Amount)
    salary_amount = employee_data[2][0]
    # Accessing the city name: Index 3 (Location Tuple), Index 1 (City Name)
    city_name = employee_data[3][1]
    
    print(f"\n3. Nested Access (Level 2):")
    print(f"   Salary Amount: {salary_amount}")
    print(f"   City Name: {city_name}")
    
    # 4. Deeply Nested Access (Level 3)
    # Accessing the latitude: Index 3 (Location Tuple), Index 0 (Coordinate Tuple), Index 0 (Latitude)
    latitude = employee_data[3][0][0]
    longitude = employee_data[3][0][1]
    
    print(f"\n4. Deeply Nested Access (Level 3 - Coordinates):")
    print(f"   Latitude: {latitude}")
    print(f"   Longitude: {longitude}")
    
    # 5. Slicing on the Nested Tuple
    # Slicing the inner coordinate tuple
    coordinates_slice = employee_data[3][0][:]
    print(f"\n5. Slicing Inner Tuple (Coordinates): {coordinates_slice}")

if __name__ == "__main__":
    demonstrate_nested_tuples()
    
print("code executed by irfan(erp:0231bca207)")
