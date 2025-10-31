# Q21. Write python code to demonstrate for statement.
def demonstrate_for_loop():
    print("--- Q21: Demonstration of the 'for' statement ---")

    # 1. Iterating over a list (most common use)
    fruits = ["apple", "banana", "cherry"]
    print("\n1. Iterating over a list:")
    for fruit in fruits:
        print(f"Fruit: {fruit}")

    # 2. Iterating using range(stop)
    print("\n2. Iterating using range() (0 to 4):")
    for i in range(5):
        print(f"Index: {i}")

    # 3. Iterating with start, stop, and step
    print("\n3. Iterating with start, stop, and step (10 down to 2, step -2):")
    for j in range(10, 1, -2):
        print(f"Value: {j}")

if __name__ == "__main__":
    demonstrate_for_loop()
    
print("code executed by irfan(erp:0231bca207)")
