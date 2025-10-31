# Q41. Write a python code to read content of a file using try, except and finally.
import os

def read_file_content(filename):
    """
    Q41: Attempts to read the content of a file. Uses try-except to handle 
    errors (like file not found) and finally for guaranteed resource cleanup.
    """
    print(f"--- Q41: Reading file content for: {filename} ---")
    file_handle = None
    
    try:
        print("1. 'try' block: Attempting to open the file...")
        # Open the file for reading ('r')
        file_handle = open(filename, 'r')
        
        # Read all content
        content = file_handle.read()
        print("2. File content successfully read:")
        print("--------------------")
        print(content.strip())
        print("--------------------")
        
    except FileNotFoundError:
        # Executes if the file does not exist
        print(f"2. 'except' block: Error - The file '{filename}' was not found.")
        
    except Exception as e:
        # Catches any other potential reading errors
        print(f"2. 'except' block: An unexpected error occurred: {e}")
        
    finally:
        # Always executes, used to close the file handle if it was successfully opened
        print("3. 'finally' block: Executing cleanup.")
        if file_handle:
            file_handle.close()
            print("4. File handle successfully closed.")
        else:
            print("4. No file was opened, no need to close.")

# --- Setup: Create a dummy file for the successful case ---
test_filename = "sample_data.txt"
with open(test_filename, "w") as f:
    f.write("This is line one.\n")
    f.write("This is line two.")

if __name__ == "__main__":
    # Case 1: Success (File exists)
    read_file_content(test_filename)
    
    print("\n" + "="*50 + "\n")
    
    # Case 2: Failure (File does not exist)
    read_file_content("non_existent_file.txt")
    
    # Cleanup: Remove the test file
    if os.path.exists(test_filename):
        os.remove(test_filename)
    
print("code executed by irfan(erp:0231bca207)")
