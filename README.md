# Student Grade Analyzer using Python

A beginner-friendly command-line application that records student marks, calculates academic performance, assigns grades, checks pass/fail status, and generates individual and class reports.

## Features

- Add multiple student records with roll number, name, and subject-wise marks.
- Validate marks (0–100) and prevent duplicate roll numbers.
- Calculate total, average, grade, and pass/fail status.
- A student passes only when they score at least 40 in every subject.
- Show highest and lowest subject marks.
- Search for a student by roll number.
- Display a class summary with class average, topper, and pass/fail counts.
- Export results to a CSV file that can be opened in Excel.
- Includes automated unit tests using Python's built-in `unittest`.

## Requirements

- Python 3.9 or later
- No third-party packages required

## Project structure

```text
Student-Grade-Analyzer-using-Python/
├── main.py
├── analyzer.py
├── tests/
│   └── test_analyzer.py
├── README.md
└── .gitignore
```

## Run the application

```bash
git clone https://github.com/krithika20081001-jpg/Student-Grade-Analyzer-using-Python.git
cd Student-Grade-Analyzer-using-Python
python main.py
```

Use `python3 main.py` if your system requires it.

## Menu options

1. Add student
2. View all student reports
3. Search student by roll number
4. View class summary
5. Export reports to CSV
6. Exit

The default subjects are Python, Mathematics, English, Computer Science, and Physics. Each subject is marked out of 100.

## Grading criteria

| Average | Grade |
| --- | --- |
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

**Pass rule:** The student must score at least 40 in every subject. Scoring below 40 in even one subject results in FAIL, regardless of the overall average.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Python concepts demonstrated

Variables, data types, conditionals, loops, functions, lists, dictionaries, exception handling, file handling, CSV processing, and modular programming.

## Future improvements

- Add a graphical interface using Tkinter.
- Store records in SQLite so they remain available after closing the program.
- Add charts to visualize subject and class performance.

## Author

Created as a Python learning project to practice programming fundamentals and problem-solving.
