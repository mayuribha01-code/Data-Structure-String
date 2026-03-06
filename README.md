# Data-Structure-String

# Assignment 5: Module 6 - Data Structures and Strings in Python

## Overview
This repository contains the Python solutions for **Assignment 5**, focusing on data structures (dictionaries and lists) as covered in Module 6 of the Python course. The assignment includes two tasks:

1. **Task 1: Create a Dictionary of Student Marks** - Demonstrates dictionary creation, key-value retrieval, and error handling for missing keys.
2. **Task 2: Demonstrate List Slicing** - Shows list creation, slicing for extraction, and reversal using slicing techniques.

Both scripts are self-contained, include inline comments for clarity, and incorporate exception handling to manage potential errors (e.g., invalid input, interruptions, or unexpected exceptions). The programs have been tested for the expected outputs.

## Files Included
- **task1_student_marks.py**: Script for Task 1.
- **task2_list_slicing.py**: Script for Task 2.
- **README.md**: This file, providing descriptions, instructions, and references.

## Task 1: Create a Dictionary of Student Marks
### Description
This program:
- Initializes a dictionary `student_marks` with sample student names (keys) and their marks (values), e.g., `{"Alice": 85, "Bob": 92, ...}`.
- Prompts the user to input a student's name.
- Retrieves and displays the marks if the name exists in the dictionary.
- Displays "Student not found." if the name is absent.
- Handles exceptions like invalid input (ValueError), user interruption (KeyboardInterrupt), and general errors.


## Task 2: Demonstrate List Slicing
### Description
This program:
- Creates a list `original_list` with numbers 1 to 10 using `range(1, 11)`.
- Extracts the first five elements via slicing (`[0:5]`), resulting in `[1, 2, 3, 4, 5]`.
- Reverses the extracted list using slicing (`[::-1]`), resulting in `[5, 4, 3, 2, 1]`.
- Prints the original list, extracted list, and reversed list.
- Includes try-except for IndexError (slicing issues) and general exceptions.


