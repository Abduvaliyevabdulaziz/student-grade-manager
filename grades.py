from collections.abc import Iterable


def parse_grade(value: str) -> int:
    grade = int(value)
    if grade < 0 or grade > 100:
        raise ValueError("Invalid input.")
    return grade


def average_grade(grades: Iterable[int]) -> float:
    values = list(grades)
    if not values:
        raise ValueError("Cannot calculate an average without grades.")
    return sum(values) / len(values)


def highest_grade(grades: Iterable[int]) -> int:
    values = list(grades)
    if not values:
        raise ValueError("Cannot find the highest grade without grades.")
    return max(values)
