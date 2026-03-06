# Task 1: Create a Dictionary of Student Marks
# This program creates a dictionary with student names as keys and marks as values.

student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 96
}
Student_input=input("Enter the Student's name:").strip().lower()

for i in student_marks:
    if i.lower()==Student_input:
        print(f"{i}'s marks:{student_marks[i]}")
    
        break
    else:
        print("Student not found") 

