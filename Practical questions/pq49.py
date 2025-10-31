# Q49. Write python code to access and remove dictionary element.
def demonstrate_dict_access_removal():
    """
    Q49: Demonstrates different ways to access and remove elements from a dictionary.
    """
    print("--- Q49: Dictionary Access and Removal ---")
    
    # Initial Dictionary
    inventory = {
        "apple": 50, 
        "banana": 120, 
        "orange": 75,
        "kiwi": 30
    }
    print(f"Initial Inventory:\n   {inventory}")
    
    # --- Accessing Elements ---
    
    # 1. Access using square brackets (Key must exist)
    print(f"\n1. Access (Square Brackets):")
    print(f"   Quantity of 'banana': {inventory['banana']}")
    
    # 2. Access using .get() (Recommended for safer access)
    print(f"\n2. Access (using .get()):")
    # Successful access
    print(f"   Quantity of 'orange': {inventory.get('orange')}")
    # Failed access (returns None or default value)
    print(f"   Quantity of 'grape' (Non-existent): {inventory.get('grape')}") 
    print(f"   Quantity of 'grape' with default 0: {inventory.get('grape', 0)}")
    
    # --- Removing Elements ---
    
    # 3. Removing using .pop(key) - returns the value and removes the item
    # Use .pop() to remove a known key and retrieve its value
    removed_banana_count = inventory.pop("banana")
    print(f"\n3. Removal (using .pop('banana')):")
    print(f"   Removed quantity: {removed_banana_count}")
    print(f"   Current Inventory:\n   {inventory}")
    
    # 4. Removing using del keyword
    # Use 'del' when you just want to remove the item and don't need the value
    del inventory["orange"]
    print(f"\n4. Removal (using del keyword for 'orange'):")
    print(f"   Current Inventory:\n   {inventory}")
    
    # 5. Removing an arbitrary item using .popitem() - removes the last inserted item (Python 3.7+ guaranteed)
    removed_item = inventory.popitem()
    print(f"\n5. Removal (using .popitem()):")
    print(f"   Removed Item: {removed_item}")
    print(f"   Final Inventory:\n   {inventory}")

if __name__ == "__main__":
    demonstrate_dict_access_removal()
    
print("code executed by irfan(erp:0231bca207)")
