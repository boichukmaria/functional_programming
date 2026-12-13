import json
from operator import attrgetter, itemgetter, methodcaller
from pathlib import Path

import pytest

from core import clean_and_rank, pipeline
from loaders import load_students
from models import StudentRank

SAMPLE = [
    {"name": " ALICE ", "age": "19", "group": " кн-11 ", "score": "8.5"},
    {"name": "bob", "age": "17", "group": "кн-12", "score": "9.1"},
    {"name": "Carol", "age": "21", "group": "кн-11", "score": "9.3"},
    {"name": "denis", "age": "20", "group": "кн-13", "score": "9.3"},
]


def test_pipeline() -> None:
    def increment(value: int) -> int:
        return value + 1

    def double(value: int) -> int:
        return value * 2

    assert pipeline(3, increment, double, increment) == 9


def test_clean_and_rank() -> None:
    result = clean_and_rank(SAMPLE, top=3)

    assert len(result) == 3
    assert result[0]["name"] == "Carol"
    assert result[1]["name"] == "Denis"
    assert result[2]["name"] == "Alice"


def test_filter_adults() -> None:
    result = clean_and_rank(SAMPLE, top=10)

    assert all(student["age"] >= 18 for student in result)
    assert len(result) == 3


def test_top_limit() -> None:
    assert len(clean_and_rank(SAMPLE, top=2)) == 2


def test_negative_top() -> None:
    with pytest.raises(ValueError):
        clean_and_rank(SAMPLE, top=-1)


def test_load_json_string() -> None:
    source = json.dumps(SAMPLE)

    assert load_students(source) == SAMPLE


def test_load_json_path(tmp_path: Path) -> None:
    path = tmp_path / "students.json"
    path.write_text(json.dumps(SAMPLE), encoding="utf-8")

    assert load_students(path) == SAMPLE


def test_load_json_string_path(tmp_path: Path) -> None:
    path = tmp_path / "students.json"
    path.write_text(json.dumps(SAMPLE), encoding="utf-8")

    assert load_students(str(path)) == SAMPLE


def test_load_open_json_file(tmp_path: Path) -> None:
    path = tmp_path / "students.json"
    path.write_text(json.dumps(SAMPLE), encoding="utf-8")

    with path.open(encoding="utf-8") as source:
        assert load_students(source) == SAMPLE


def test_load_list() -> None:
    assert load_students(SAMPLE) == SAMPLE


def test_load_csv_path(tmp_path: Path) -> None:
    path = tmp_path / "students.csv"
    path.write_text(
        "name,age,group,score\n" "Alice,19,KN-11,8.5\n" "Bob,20,KN-12,9.1\n",
        encoding="utf-8",
    )

    result = load_students(path)

    assert len(result) == 2
    assert result[0]["name"] == "Alice"


def test_load_csv_string_path(tmp_path: Path) -> None:
    path = tmp_path / "students.csv"
    path.write_text(
        "name,age,group,score\nAlice,19,KN-11,8.5\n",
        encoding="utf-8",
    )

    assert len(load_students(str(path))) == 1


def test_load_open_csv_file(tmp_path: Path) -> None:
    path = tmp_path / "students.csv"
    path.write_text(
        "name,age,group,score\nAlice,19,KN-11,8.5\n",
        encoding="utf-8",
    )

    with path.open(encoding="utf-8") as source:
        result = load_students(source)

    assert result[0]["name"] == "Alice"


def test_load_csv_text() -> None:
    source = "name,age,group,score\nAlice,19,KN-11,8.5"

    assert load_students(source)[0]["name"] == "Alice"


def test_invalid_list() -> None:
    with pytest.raises(ValueError):
        load_students([1, 2, 3])


def test_unsupported_type() -> None:
    with pytest.raises(TypeError):
        load_students(123)


def test_operator_itemgetter() -> None:
    student = {"name": "Alice", "score": 8.5}

    assert itemgetter("name")(student) == "Alice"


def test_operator_attrgetter() -> None:
    student = StudentRank("Alice", 19, "КН-11", 8.5)

    assert attrgetter("score")(student) == 8.5


def test_operator_methodcaller() -> None:
    strip = methodcaller("strip")

    assert strip("  Alice  ") == "Alice"


def test_student_rank_equal() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Alice", 19, "КН-11", 8.5)

    assert first == second


def test_student_rank_less_than() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Bob", 20, "КН-12", 9.1)

    assert first < second


def test_student_rank_greater_than() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Bob", 20, "КН-12", 9.1)

    assert second > first


def test_student_rank_less_equal() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Bob", 20, "КН-12", 9.1)

    assert first <= second


def test_student_rank_greater_equal() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Bob", 20, "КН-12", 9.1)

    assert second >= first


def test_student_rank_not_equal() -> None:
    first = StudentRank("Alice", 19, "КН-11", 8.5)
    second = StudentRank("Bob", 20, "КН-12", 9.1)

    assert first != second


def test_student_rank_sorted() -> None:
    students = [
        StudentRank("Alice", 19, "КН-11", 8.5),
        StudentRank("Bob", 20, "КН-12", 9.1),
        StudentRank("Carol", 21, "КН-13", 7.5),
    ]

    result = sorted(students)

    assert result[0].name == "Carol"
    assert result[-1].name == "Bob"


def test_student_rank_foreign_type() -> None:
    student = StudentRank("Alice", 19, "КН-11", 8.5)

    assert student.__eq__(10) is NotImplemented
    assert student.__lt__(10) is NotImplemented
