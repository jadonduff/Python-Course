# Unit 11 - Lab 2: Class with a Collection
# ===========================================
# Build a Classroom class that manages a collection of students.
# Builds on: dicts (Unit 6), loops (Unit 5), functions (Unit 7).
#
# CLASS — Student
#   __init__(self, name, grade)
#     name: str, grade: int (0-100)
#   letter_grade(self)
#     → Returns "A","B","C","D", or "F" based on grade
#        (A≥90, B≥80, C≥70, D≥60, else F)
#   __str__(self)
#     → "Student(name=<n>, grade=<g>, letter=<l>)"
#
# CLASS — Classroom
#   __init__(self, subject)
#     subject: str
#     students: empty list (created in __init__)
#
#   add_student(self, student)
#     → Appends a Student object to the students list
#     → Prints: "Added <name> to <subject>."
#
#   remove_student(self, name)
#     → Removes the student with that name (case-insensitive match)
#     → Prints: "Removed <name>." or "Student <name> not found."
#
#   class_average(self)
#     → Returns the average grade of all students (float)
#     → Returns 0.0 if no students
#
#   top_student(self)
#     → Returns the Student object with the highest grade
#     → Returns None if no students
#
#   failing_students(self)
#     → Returns a list of Student objects with grade < 60
#
#   print_roster(self)
#     → Prints all students sorted by grade descending:
#         === <subject> Roster ===
#         1. Alice       95  A
#         2. Bob         78  C
#         ...
#         Class average: 86.5
#
#   __str__(self)
#     → "Classroom(subject=<s>, students=<n>)"
#
# Demonstrate with at least 5 students, then call all methods.
#
# Constraints:
#   - students list must live in self (created in __init__)
#   - top_student must return the Student object (not just the grade)
#   - Use sorted() with a key function for print_roster

