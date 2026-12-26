# Student Performance Application – LO5

This Python application reads student data from a CSV file, calculates grades and pass/fail status, and generates a performance report.

## Project files
- `student_app.py` – Main application
- `student_data.csv` – Student dataset
- `tests/test_student_app.py` – Automated tests
- `.github/workflows/ci.yml` – GitHub Actions workflow

## How to run
Run the application:
`python student_app.py`

## How to test
Install pytest:
`pip install pytest`

Run the tests:
`python -m pytest -v`

## Continuous Integration
GitHub Actions automatically runs the tests when code is pushed to the repository.