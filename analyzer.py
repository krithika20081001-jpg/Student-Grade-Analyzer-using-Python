"""Core functions for the Student Grade Analyzer."""

from typing import Dict, List, Any

PASS_MARK = 40
GRADE_SCALE = (
    (90, "A+"),
    (80, "A"),
    (70, "B"),
    (60, "C"),
    (50, "D"),
)


def validate_marks(marks: Dict[str, int]) -> None:
    """Raise ValueError when marks are empty or outside the 0–100 range."""
    if not marks:
        raise ValueError("At least one subject is required.")
    for subject, mark in marks.items():
        if not isinstance(mark, int) or isinstance(mark, bool):
            raise ValueError(f"Marks for {subject} must be a whole number.")
        if not 0 <= mark <= 100:
            raise ValueError(f"Marks for {subject} must be between 0 and 100.")


def calculate_total(marks: Dict[str, int]) -> int:
    validate_marks(marks)
    return sum(marks.values())


def calculate_average(marks: Dict[str, int]) -> float:
    return calculate_total(marks) / len(marks)


def calculate_grade(average: float) -> str:
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    for minimum, grade in GRADE_SCALE:
        if average >= minimum:
            return grade
    return "F"


def get_result(marks: Dict[str, int]) -> str:
    validate_marks(marks)
    return "PASS" if all(mark >= PASS_MARK for mark in marks.values()) else "FAIL"


def build_student_report(student: Dict[str, Any]) -> Dict[str, Any]:
    marks = student["marks"]
    validate_marks(marks)
    average = calculate_average(marks)
    highest_subject = max(marks, key=marks.get)
    lowest_subject = min(marks, key=marks.get)
    return {
        "roll_number": str(student["roll_number"]),
        "name": student["name"],
        "marks": dict(marks),
        "total": calculate_total(marks),
        "maximum_total": len(marks) * 100,
        "average": average,
        "grade": calculate_grade(average),
        "result": get_result(marks),
        "highest_subject": highest_subject,
        "highest_mark": marks[highest_subject],
        "lowest_subject": lowest_subject,
        "lowest_mark": marks[lowest_subject],
    }


def build_class_summary(students: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not students:
        raise ValueError("No student records are available.")
    reports = [build_student_report(student) for student in students]
    passed = sum(report["result"] == "PASS" for report in reports)
    averages = [report["average"] for report in reports]
    top = max(reports, key=lambda report: report["average"])
    bottom = min(reports, key=lambda report: report["average"])
    return {
        "student_count": len(reports),
        "class_average": sum(averages) / len(averages),
        "pass_count": passed,
        "fail_count": len(reports) - passed,
        "topper": top,
        "lowest_performer": bottom,
    }
