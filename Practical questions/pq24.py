# Q24. Write python code to demonstrate index and value enumeration.
def demonstrate_enumeration():
    print("--- Q24: Demonstration of Index and Value Enumeration using enumerate() ---")
    
    data_list = ["Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
    
    print("Iterating over the list using enumerate() (default start=0):")
    
    # Default iteration: index starts at 0
    for index, value in enumerate(data_list):
        print(f"Index: {index}, Value: {value}")
        
    print("\nStarting enumeration from a different index (e.g., start=100):")
    
    # The 'start' parameter allows custom starting indices
    for index, value in enumerate(data_list, start=100):
        print(f"Item ID: {index}, Planet: {value}")


if __name__ == "__main__":
    demonstrate_enumeration()
    
print("code executed by irfan(erp:0231bca207)")
