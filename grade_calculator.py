# grade_calculator.py

from utils import (
    validate_grade,
    calculate_average,
    assign_letter_grade,
    find_class_extremes
)

students = {}

print("📘 Grade Calculator")
print("Enter student names (press Enter without typing a name to finish)\n")

# Input loop for students
while True:
    name = input("Enter student name: ").strip()

    if name == "":
        break

    grades = []

    # Collect 3 grades per student
    for i in range(1, 4):
        while True:
            try:
                score = input(f"  Enter grade {i} for {name}: ")
                valid_score = validate_grade(score)
                grades.append(valid_score)
                break
            except ValueError as e:
                print("   ❌", e)

    students[name] = grades
    print()

# Final Report
print("\nName            Average  Letter Grade")
print("------------------------------------")

for name, grades in students.items():
    avg = calculate_average(grades)
    letter = assign_letter_grade(avg)
    print(f"{name:<15} {avg:>7.2f}   {letter}")

# Bonus: Class extremes
if students:
    high_name, high_avg, low_name, low_avg = find_class_extremes(students)
    print(f"\nHighest average: {high_name} ({high_avg:.2f})")
    print(f"Lowest average: {low_name} ({low_avg:.2f})")
