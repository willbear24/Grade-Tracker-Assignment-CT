# Student Grade Tracker

A simple Python project for Coding Temple that takes a .csv file of student grade data and accomplished several tasks, using functions, listed below:

## Function	                    What it does
load_students(filepath)	        Reads CSV, returns list of dicts
calculate_average(grades)	    Averages grade values, skips missing
get_letter_grade(average)	    Converts number → A/B/C/D/F
generate_report(students)	    Builds class summary dict
write_report(report, filepath)	Writes formatted report to file

## Setup

1. Clone this repo
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python3 student-grade-tracker/grade_tracker.py`