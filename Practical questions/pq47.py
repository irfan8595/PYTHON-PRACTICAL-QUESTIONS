# Q47. Write python code to demonstrate set operations.
def demonstrate_set_operations():
    """
    Q47: Demonstrates common set operations: Union, Intersection, Difference, and Symmetric Difference.
    """
    print("--- Q47: Set Operations Demonstration ---")
    
    # Define two example sets
    set_a = {1, 2, 3, 4, 5}
    set_b = {4, 5, 6, 7, 8}
    
    print(f"Set A: {set_a}")
    print(f"Set B: {set_b}")
    
    # 1. Union (Elements in A OR B)
    # Operator: | (pipe) or Method: .union()
    union_set = set_a | set_b
    union_set_method = set_a.union(set_b)
    print("\n1. Union (A | B):")
    print(f"   Result: {union_set}")
    
    # 2. Intersection (Elements in A AND B)
    # Operator: & (ampersand) or Method: .intersection()
    intersection_set = set_a & set_b
    intersection_set_method = set_a.intersection(set_b)
    print("\n2. Intersection (A & B):")
    print(f"   Result: {intersection_set}")
    
    # 3. Difference (Elements in A BUT NOT B)
    # Operator: - (minus) or Method: .difference()
    difference_a_minus_b = set_a - set_b
    difference_b_minus_a = set_b.difference(set_a)
    print("\n3. Difference:")
    print(f"   A - B (In A, Not in B): {difference_a_minus_b}")
    print(f"   B - A (In B, Not in A): {difference_b_minus_a}")
    
    # 4. Symmetric Difference (Elements in A OR B, BUT NOT in BOTH)
    # Operator: ^ (caret) or Method: .symmetric_difference()
    symmetric_difference_set = set_a ^ set_b
    symmetric_difference_set_method = set_a.symmetric_difference(set_b)
    print("\n4. Symmetric Difference (A ^ B):")
    print(f"   Result: {symmetric_difference_set}")

if __name__ == "__main__":
    demonstrate_set_operations()
    
print("code executed by irfan(erp:0231bca207)")
