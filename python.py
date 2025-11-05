# GradeBook Analyzer
# Student Name: Harshit Dalal
# Roll No- 2501420058
# Title: GradeBook Analyzer Lab 2

import csv

def print_menu():
    print("\nGradeBook Analyzer Menu")
    print("1. Manual Entry")
    print("2. Import from CSV")
    print("3. Exit")

def manual_entry():
    students = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        mark = float(input("Enter marks: "))
        students[name] = mark
    return students

def csv_entry(filename):
    students = {}
    with open(filename, mode='r') as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header
        for row in reader:
            name, mark = row
            students[name] = float(mark)
    return students

def calculate_average(marks):
    return sum(marks) / len(marks) if marks else 0

def calculate_median(marks):
    marks = sorted(marks)
    n = len(marks)
    mid = n // 2
    if n % 2 == 0:
        return (marks[mid - 1] + marks[mid]) / 2
    return marks[mid]

def find_max(marks):
    return max(marks) if marks else 0

def find_min(marks):
    return min(marks) if marks else 0

def assign_grades(students):
    grades = {}
    for name, mark in students.items():
        if mark >= 90:
            grades[name] = 'A'
        elif mark >= 80:
            grades[name] = 'B'
        elif mark >= 70:
            grades[name] = 'C'
        elif mark >= 60:
            grades[name] = 'D'
        else:
            grades[name] = 'F'
    return grades

def count_grade_distribution(grades):
    distribution = {'A':0, 'B':0, 'C':0, 'D':0, 'F':0}
    for grade in grades.values():
        distribution[grade] += 1
    return distribution

def pass_fail_lists(students):
    passed = [name for name, mark in students.items() if mark >= 40]
    failed = [name for name, mark in students.items() if mark < 40]
    return passed, failed

def print_table(students, grades):
    print("\nName\tMarks\tGrade")
    print("-" * 25)
    for name, mark in students.items():
        print(f"{name}\t{mark}\t{grades[name]}")

def main():
    while True:
        print_menu()
        choice = input("Choose option: ")
        if choice == '1':
            students = manual_entry()
        elif choice == '2':
            filename = input("Enter CSV filename: ")
            students = csv_entry(filename)
        elif choice == '3':
            print("Exiting GradeBook Analyzer.")
            break
        else:
            print("Invalid choice. Try again.")
            continue

        if not students:
            print("No data provided.")
            continue

        marks = list(students.values())
        print("\n--- GradeBook Analysis ---")
        print(f"Average: {calculate_average(marks):.2f}")
        print(f"Median : {calculate_median(marks):.2f}")
        print(f"Max    : {find_max(marks)}")
        print(f"Min    : {find_min(marks)}")

        grades = assign_grades(students)
        distribution = count_grade_distribution(grades)
        print("Grade Distribution:", distribution)

        passed, failed = pass_fail_lists(students)
        print(f"\nPassed ({len(passed)}): {passed}")
        print(f"Failed ({len(failed)}): {failed}")

        print_table(students, grades)
        print("\nAnalysis complete. Run again or exit.")

if __name__ == "__main__":
    main()
