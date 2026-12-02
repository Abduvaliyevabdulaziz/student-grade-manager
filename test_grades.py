import pytest

import app as student_app
from grades import average_grade, highest_grade, parse_grade


@pytest.mark.parametrize(("value", "expected"), [("0", 0), ("100", 100), ("75", 75)])
def test_parse_grade_accepts_valid_integer_grades(value, expected):
    assert parse_grade(value) == expected


@pytest.mark.parametrize("value", ["not-a-number", "-1", "101"])
def test_parse_grade_rejects_invalid_grades(value):
    with pytest.raises(ValueError):
        parse_grade(value)


def test_average_grade_calculates_mean():
    assert average_grade([80, 90, 100]) == 90


def test_average_grade_rejects_empty_input():
    with pytest.raises(ValueError, match="without grades"):
        average_grade([])


def test_highest_grade_returns_maximum():
    assert highest_grade([80, 100, 90]) == 100


def test_highest_grade_rejects_empty_input():
    with pytest.raises(ValueError, match="without grades"):
        highest_grade([])


def test_grade_routes_use_current_student_grades(monkeypatch):
    monkeypatch.setattr(
        student_app,
        "students",
        [
            {"id": 1, "name": "Ada", "grade": 80},
            {"id": 2, "name": "Lin", "grade": 100},
        ],
    )
    client = student_app.app.test_client()

    assert client.get("/average_grade").get_data(as_text=True) == "Average Grade: 90.00"
    assert client.get("/highest_grade").get_data(as_text=True) == "Highest Grade: 100"
