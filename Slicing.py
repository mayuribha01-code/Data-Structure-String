# Task 2: Demonstrate List Slicing
# This program creates a list of numbers from 1 to 10.
# It extracts the first five elements using slicing, reverses them, and prints both lists.
# Exception handling: Uses try-except for any potential errors in list operations or input (though minimal here).
# Note: No user input is required, but a general try-except block ensures robustness.

try:
    # Create the original list using range and list comprehension
    original_list = list(range(1, 11))  # Generates [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Extract first five elements using slicing [0:5]
    extracted_list = original_list[0:5]
    
    # Reverse the extracted list using slicing [::-1]
    reversed_extracted = extracted_list[::-1]
    
    # Print the results (formatted to match expected output style)
    print(f"Original list: {original_list}")
    print(f"Extracted first five elements: {extracted_list}")
    print(f"Reversed extracted elements: {reversed_extracted}")
    
except IndexError:
    print("Error: Invalid slicing indices.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")