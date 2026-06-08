import csv

# Helpful Constants
SUBJECTS = ["math", "science", "english", "history"]
MISSING_GRADE = "grade missing"

# ============================================================
# FUNCTION 1: Load data from CSV
# ============================================================

def load_students(filepath: str) -> list[dict]:
    students = []

    # Reads each line and row of the .csv file
    try:
        with open(filepath, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                for field in SUBJECTS:
                    value = row.get(
                        field, ""
                    )  # Asks dictionary for value under the key field
                    row[field] = (
                        int(value) if value else MISSING_GRADE
                    )  # Turns all values into integers and inputs "grade missing" if there is no grade for that field
                students.append(row)  # Adds it to students[]
        print(
            f"Loaded {len(students)} student records."
        )  # Prints how many student records were loaded.
    except FileNotFoundError:  # Error handling for FNF
        print(f"File not found: {filepath}")
        return []
    except (KeyError, ValueError):  # Error handling for KE and VE
        print("Invalid data in CSV. Check that each row has a numeric 'score' value.")
        return []

    return students

# ============================================================
# FUNCTION 2: Calculate average, handling missing values
# ============================================================

def calculate_average(grades: list) -> float | None:
    valid_grades = []  # Empty list for validated grades to enter

    for grade in grades:
        if grade != "" and grade is not None:  # Checks if grade is not empty or None
            try:
                converted_grade = float(grade)  # Converts grades into floats
                valid_grades.append(
                    converted_grade
                )  # Adds converted grades to valid_grades
            except:
                continue

    if not valid_grades:  # If there are no grades, return None
        return None

    # Simple calculation of averages with the total of valid grades divided by length of valid grades.
    total = sum(valid_grades)
    average = total / len(valid_grades)

    return round(average, 1)  # Rounds the average to one decimal place

# ============================================================
# FUNCTION 3: Assign letter grade
# ============================================================

def get_letter_grade(average: float | None) -> str:
    if (
        average is None
    ):  # If no grades are provided, the average will be None and return "N/A"
        return "N/A"

    try:
        average = float(average)  # Convert average to a float
    except (TypeError, ValueError):  # Error handling
        return "N/A"

    # Letter grade assigning
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# ============================================================
# FUNCTION 4: Generate summary report
# ============================================================

def generate_report(students: list[dict]) -> dict:
    student_summaries = []
    class_averages = []
    grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0, "N/A": 0}

    for student in students:
        grades = [student.get(subject) for subject in SUBJECTS]
        average = calculate_average(grades)
        grade = get_letter_grade(average)

        student_summaries.append(
            {
                "name": student.get("student_name", student.get("name", "")),
                "average": average,
                "grade": grade,
            }
        )

        class_averages.append(average)
        grade_distribution[grade] = grade_distribution.get(grade, 0) + 1

    valid_averages = [average for average in class_averages if average is not None]

    if valid_averages:
        class_average = round(sum(valid_averages) / len(valid_averages), 1)
        highest_average = max(valid_averages)
        lowest_average = min(valid_averages)
    else:
        class_average = None
        highest_average = None
        lowest_average = None

    return {
        "total_students": len(students),
        "class_average": class_average,
        "highest_average": highest_average,
        "lowest_average": lowest_average,
        "grade_distribution": grade_distribution,
        "students": student_summaries,
    }


# ============================================================
# FUNCTION 5: Write report to a file
# ============================================================

def write_report(report: dict, filepath: str) -> None:
    with open(filepath, "w") as file:
        print("===========================", file=file)
        print("STUDENT GRADE REPORT", file=file)
        print("===========================", file=file)
        print(f"Total students: {report['total_students']}", file=file)
        print(f"Class average:  {report['class_average']}", file=file)
        print(f"Highest average: {report['highest_average']}", file=file)
        print(f"Lowest average:  {report['lowest_average']}", file=file)
        print("", file=file)
        print("Grade Distribution:", file=file)
        for grade in ["A", "B", "C", "D", "F", "N/A"]:
            print(f"  {grade}: {report['grade_distribution'].get(grade, 0)}", file=file)
        print("", file=file)
        print("Individual Results:", file=file)
        for student in report["students"]:
            average = student["average"]
            average_text = f"{average:.1f}" if average is not None else "N/A"
            print(
                f"  {student['name']:<20} Avg: {average_text}  Grade: {student['grade']}",
                file=file,
            )


# ============================================================
# MAIN — do not modify
# ============================================================

def main():
    print("Loading student data...")
    students = load_students("student-grade-tracker/data/students.csv")
    print(f"Loaded {len(students)} students.")

    print("Generating report...")
    report = generate_report(students)

    print("\n--- Summary ---")
    print(f"Total students:   {report['total_students']}")
    print(f"Class average:    {report['class_average']}")
    print(f"Highest average:  {report['highest_average']}")
    print(f"Lowest average:   {report['lowest_average']}")

    print("\nGrade Distribution:")
    for grade, count in sorted(report["grade_distribution"].items()):
        print(f"  {grade}: {count}")

    print("\nTop 5 students:")
    sorted_students = sorted(
        [s for s in report["students"] if s["average"] is not None],
        key=lambda s: s["average"],
        reverse=True
    )
    for s in sorted_students[:5]:
        print(f"  {s['name']:<20} {s['average']:.1f}  ({s['grade']})")

    write_report(report, "grade_report.txt")
    print("\nReport written to grade_report.txt")


if __name__ == "__main__":
    main()