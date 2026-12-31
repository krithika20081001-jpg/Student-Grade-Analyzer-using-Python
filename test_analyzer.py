import unittest

from analyzer import (
    build_class_summary,
    build_student_report,
    calculate_average,
    calculate_grade,
    calculate_total,
    get_result,
    validate_marks,
)


class TestStudentGradeAnalyzer(unittest.TestCase):
    def setUp(self):
        self.marks = {"Python": 95, "Maths": 85, "English": 90}

    def test_total(self):
        self.assertEqual(calculate_total(self.marks), 270)

    def test_average(self):
        self.assertAlmostEqual(calculate_average(self.marks), 90.0)

    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90), "A+")
        self.assertEqual(calculate_grade(89.99), "A")
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(49.99), "F")

    def test_pass_when_every_subject_is_at_least_40(self):
        self.assertEqual(get_result({"Python": 40, "Maths": 80}), "PASS")

    def test_fail_when_one_subject_is_below_40(self):
        self.assertEqual(get_result({"Python": 39, "Maths": 99}), "FAIL")

    def test_invalid_mark_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_marks({"Python": 101})

    def test_empty_marks_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total({})

    def test_student_report(self):
        report = build_student_report({
            "roll_number": "101",
            "name": "Anu",
            "marks": self.marks,
        })
        self.assertEqual(report["total"], 270)
        self.assertEqual(report["grade"], "A+")
        self.assertEqual(report["result"], "PASS")
        self.assertEqual(report["highest_subject"], "Python")
        self.assertEqual(report["lowest_subject"], "Maths")

    def test_class_summary(self):
        students = [
            {"roll_number": "1", "name": "Anu",
             "marks": {"Python": 90, "Maths": 80}},
            {"roll_number": "2", "name": "Bala",
             "marks": {"Python": 30, "Maths": 60}},
        ]
        summary = build_class_summary(students)
        self.assertEqual(summary["student_count"], 2)
        self.assertEqual(summary["pass_count"], 1)
        self.assertEqual(summary["fail_count"], 1)
        self.assertEqual(summary["topper"]["name"], "Anu")

    def test_empty_class_summary_is_rejected(self):
        with self.assertRaises(ValueError):
            build_class_summary([])


if __name__ == "__main__":
    unittest.main()
