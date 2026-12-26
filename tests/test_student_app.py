
import pytest
from student_app import get_grade, get_status, load_students, build_report


def test_grade_calculation():
    assert get_grade(85) == "A"
    assert get_grade(75) == "B"
    assert get_grade(65) == "C"
    assert get_grade(55) == "D"
    assert get_grade(40) == "F"


def test_grade_boundaries():
    assert get_grade(100) == "A"
    assert get_grade(80) == "A"
    assert get_grade(70) == "B"
    assert get_grade(60) == "C"
    assert get_grade(50) == "D"
    assert get_grade(0) == "F"


def test_invalid_marks():
    for mark in [-5, 105, "abc"]:
        with pytest.raises(ValueError):
            get_grade(mark)


def test_student_status():
    assert get_status(50) == "PASS"
    assert get_status(85) == "PASS"
    assert get_status(49) == "FAIL"
    assert get_status(0) == "FAIL"


def test_load_students(tmp_path):
    csv_file = tmp_path / "test_students.csv"
    csv_file.write_text(
        "Student_ID,Name,Age,Course,Mark\n"
        "101,Aisha,19,AI,85\n",
        encoding="utf-8"
    )

    students = load_students(csv_file)

    assert len(students) == 1
    assert students[0]["name"] == "Aisha"
    assert students[0]["mark"] == 85


def test_invalid_csv_data(tmp_path):
    csv_file = tmp_path / "invalid_students.csv"
    csv_file.write_text(
        "Student_ID,Name,Age,Course,Mark\n"
        "101,Aisha,19,AI,120\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_students(csv_file)


def test_build_report():
    students = [
        {
            "student_id": 101,
            "name": "Aisha",
            "age": 19,
            "course": "AI",
            "mark": 85
        },
        {
            "student_id": 102,
            "name": "Omar",
            "age": 21,
            "course": "Computing",
            "mark": 45
        }
    ]

    report = build_report(students)

    assert report["total_students"] == 2
    assert report["passed"] == 1
    assert report["failed"] == 1
    assert report["average"] == 65.0
