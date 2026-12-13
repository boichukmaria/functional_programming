from collections.abc import Callable
from functools import partial, reduce
from operator import itemgetter, methodcaller
from typing import Any, cast

from loaders import StudentData, load_students

get_name = itemgetter("name")
get_age = itemgetter("age")
get_group = itemgetter("group")
get_score = itemgetter("score")

strip_text = methodcaller("strip")
title_text = methodcaller("title")


def pipeline(value: Any, *functions: Callable[[Any], Any]) -> Any:
    return reduce(lambda result, function: function(result), functions, value)


def normalize_student(student: StudentData) -> StudentData:
    return {
        "name": title_text(strip_text(str(get_name(student)))),
        "age": int(get_age(student)),
        "group": title_text(strip_text(str(get_group(student)))),
        "score": float(get_score(student)),
    }


def is_adult(student: StudentData) -> bool:
    return int(student["age"]) >= 18


def student_sort_key(student: StudentData) -> tuple[float, str]:
    return -float(get_score(student)), str(get_name(student))


def take_top(
    count: int,
    students: list[StudentData],
) -> list[StudentData]:
    return students[:count]


def clean_and_rank(
    path_or_str: Any,
    top: int = 3,
) -> list[StudentData]:
    if top < 0:
        raise ValueError("Кількість записів Top-N не може бути від'ємною")

    students = load_students(path_or_str)

    result = pipeline(
        students,
        partial(map, normalize_student),
        partial(filter, is_adult),
        list,
        partial(sorted, key=student_sort_key),
        partial(take_top, top),
    )

    return cast(list[StudentData], result)
