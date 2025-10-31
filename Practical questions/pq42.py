# Q42. Python code to create and modify a list.
def demonstrate_list_operations():
    """
    Q42: Demonstrates how to create a list and perform common modification operations.
    """
    print("--- Q42: List Creation and Modification ---")
    
    # 1. Creation: Lists are created using square brackets []
    my_list = [10, 20, "apple", 40.5]
    print(f"1. Initial List: {my_list}")
    
    # 2. Accessing: Lists are zero-indexed
    print(f"   First element: {my_list[0]}")
    
    # 3. Modification (by index): Change an existing element
    my_list[2] = "banana"
    print(f"2. List after element modification (index 2): {my_list}")
    
    # 4. Adding elements (at the end): using .append()
    my_list.append(50)
    print(f"3. List after using .append(50): {my_list}")
    
    # 5. Adding elements (at a specific index): using .insert()
    my_list.insert(1, 15)
    print(f"4. List after using .insert(1, 15): {my_list}")
    
    # 6. Removing elements (by value): using .remove()
    if 40.5 in my_list:
        my_list.remove(40.5)
    print(f"5. List after using .remove(40.5): {my_list}")
    
    # 7. Removing elements (by index): using .pop()
    popped_element = my_list.pop(3) # Removes the element at index 3
    print(f"6. List after using .pop(3): {my_list}")
    print(f"   Element removed by pop: {popped_element}")
    
    # 8. Concatenation: Adding another list
    new_items = ["orange", 99]
    my_list.extend(new_items)
    print(f"7. List after using .extend(['orange', 99]): {my_list}")

if __name__ == "__main__":
    demonstrate_list_operations()
    
print("code executed by irfan(erp:0231bca207)")
