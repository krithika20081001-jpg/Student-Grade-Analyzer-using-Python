"""Command-line interface for the Student Grade Analyzer."""

import csv
from pathlib import Path

from analyzer import build_class_summary, build_student_report

SUBJECTS = ["Python", "Mathematics", "English", "Computer Science", "Physics"]
students = []


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def read_mark(subject):
    while True:
        try:
            mark = int(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid whole number.")


def add_student():
    print("\n--- Add Student ---")
    roll_number = read_non_empty("Enter roll number: ")
    if any(s["roll_number"].casefold() == roll_number.casefold() for s in students):
        print("A student with this roll number already exists.")
        return

    name = read_non_empty("Enter student name: ")
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = read_mark(subject)

    students.append({"roll_number": roll_number, "name": name, "marks": marks})
    print(f"\nStudent {name} added successfully.")


def print_report(student):
    report = build_student_report(student)
    print("\n" + "=" * 48)
    print("             STUDENT PERFORMANCE REPORT")
    print("=" * 48)
    print(f"Name        : {report['name']}")
    print(f"Roll number : {report['roll_number']}")
    print("-" * 48)
    print(f"{'Subject':<25}{'Marks':>10}")
    print("-" * 48)
    for subject, mark in report["marks"].items():
        print(f"{subject:<25}{mark:>10}")
    print("-" * 48)
    print(f"Total       : {report['total']} / {report['maximum_total']}")
    print(f"Average     : {report['average']:.2f}%")
    print(f"Grade       : {report['grade']}")
    print(f"Result      : {report['result']}")
    print(f"Highest     : {report['highest_subject']} ({report['highest_mark']})")
    print(f"Lowest      : {report['lowest_subject']} ({report['lowest_mark']})")
    print("=" * 48)


def view_all_reports():
    if not students:
        print("\nNo student records found. Add a student first.")
        return
    for student in students:
        print_report(student)


def search_student():
    if not students:
        print("\nNo student records found.")
        return
    roll_number = read_non_empty("Enter roll number to search: ")
    for student in students:
        if student["roll_number"].casefold() == roll_number.casefold():
            print_report(student)
            return
    print("Student not found.")


def show_class_summary():
    if not students:
        print("\nNo student records available for summary.")
        return
    summary = build_class_summary(students)
    print("\n--- CLASS PERFORMANCE SUMMARY ---")
    print(f"Number of students : {summary['student_count']}")
    print(f"Class average      : {summary['class_average']:.2f}%")
    print(f"Passed             : {summary['pass_count']}")
    print(f"Failed             : {summary['fail_count']}")
    print(f"Top performer      : {summary['topper']['name']} "
          f"({summary['topper']['average']:.2f}%)")
    print(f"Lowest average     : {summary['lowest_performer']['name']} "
          f"({summary['lowest_performer']['average']:.2f}%)")


def export_csv():
    if not students:
        print("\nNo student records to export.")
        return
    output_path = Path("student_report.csv")
    headers = ["Roll Number", "Name"] + SUBJECTS + [
        "Total", "Average (%)", "Grade", "Result"
    ]
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        for student in students:
            report = build_student_report(student)
            row = {
                "Roll Number": report["roll_number"],
                "Name": report["name"],
                "Total": report["total"],
                "Average (%)": f"{report['average']:.2f}",
                "Grade": report["grade"],
                "Result": report["result"],
            }
            row.update(report["marks"])
            writer.writerow(row)
    print(f"\nReport exported successfully to: {output_path.resolve()}")


def main():
    print("=" * 48)
    print("           STUDENT GRADE ANALYZER")
    print("=" * 48)
    while True:
        print("\n1. Add student")
        print("2. View all student reports")
        print("3. Search student by roll number")
        print("4. View class summary")
        print("5. Export reports to CSV")
        print("6. Exit")
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_reports()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_class_summary()
        elif choice == "5":
            export_csv()
        elif choice == "6":
            print("\nThank you for using Student Grade Analyzer!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
