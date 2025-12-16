# Student-result-management-system
Project Overview
This project is a console-based Student Result Management System written in Python. It is designed to manage basic student academic records using only core Python concepts like lists, functions, loops, and conditional statements. The system allows adding students, calculating results, displaying records, and searching data without using databases or external libraries.

Data Storage Design
The project uses three parallel lists: roll_numbers, names, and marks_list. Each index represents one student. While this works for small-scale programs, it’s fragile. If one list gets out of sync, the entire data integrity breaks. A dictionary or class-based structure would be safer and more scalable.

Marks Handling Logic
Marks are stored as a list of five integers for each student inside marks_list. This nested list approach is logical and shows understanding of list-of-lists. However, the number of subjects is hardcoded, making the system inflexible. Any curriculum change requires code modification.

Percentage Calculation Function
The calculate_percentage() function manually sums marks using a loop and divides by the total subjects. This demonstrates loop usage correctly, but it ignores input validation. If marks are missing or zero-length lists occur, the function will crash due to division by zero.

Grade Calculation Logic
The calculate_grade() function uses a clear if-elif ladder to assign grades based on percentage ranges. The logic is straightforward and readable. However, grading criteria are fixed and cannot be changed dynamically, limiting real-world applicability.

Add Student Functionality
The add_student() function collects roll number, name, and marks via user input and appends them to lists. It works, but it blindly accepts data. There is no validation for duplicate roll numbers, negative marks, or marks above limits, which makes the data unreliable.

Display All Records Feature
The display_all() function iterates over stored records, calculates results, and prints them neatly. It also determines pass/fail status logically. However, formatting is basic and not user-friendly for large datasets. There is no sorting or filtering capability.

Search Functionality
The search_student() function performs a linear search based on roll number. This is acceptable for small data sizes but inefficient for large datasets. There’s no early validation or indexing, and repeated searches will become slow as data grows.

Menu-Driven Control Flow
The infinite while True loop creates a menu-driven interface that keeps the program running until exit. This is good for usability. However, input handling is weak—any unexpected input type (like letters instead of numbers) can crash the program.

Overall Strengths and Limitations
This project is solid for beginners and clearly demonstrates understanding of Python fundamentals. But it is not production-ready. It lacks data validation, scalability, persistence (no file/database storage), and structured data modeling. To level this up, you must move to dictionaries or classes and add proper error handling.
