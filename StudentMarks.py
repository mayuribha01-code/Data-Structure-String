# Task 1: Create a Dictionary of Student Marks
# This program creates a dictionary with student names as keys and marks as values.
# It prompts the user for a student name, retrieves the marks if found (case-insensitive, e.g., "Alice" matches "alice"), 
# and handles cases where the student is not in the dictionary.
# Exception handling: Uses try-except for input validation to catch any ValueError or KeyboardInterrupt during input.

# Pre-populate the dictionary with sample student data (keys stored in original casing for display)
student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 96
}

try:
    # Prompt user for input
    student_input = input("Enter the student's name: ").strip().lower()  # Strip whitespace and convert to lowercase for case-insensitive matching
    
    # Search for matching student name ignoring case
    found = False
    for name in student_marks:
        if name.lower() == student_input:
            print(f"{name}'s marks: {student_marks[name]}")  # Display using original casing
            found = True
            break
    
    if not found:
        print("Student not found.")
        
except ValueError:
    print("Invalid input. Please enter a valid student name.")
except KeyboardInterrupt:
    print("\nProgram interrupted by user.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")