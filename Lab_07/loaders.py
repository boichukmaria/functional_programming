import csv
import io
import json
from functools import singledispatch
from pathlib import Path
from typing import Any, cast

StudentData = dict[str, Any]


def _load_csv(text: str) -> list[StudentData]:
    reader = csv.DictReader(io.StringIO(text))
    return [dict(row) for row in reader]


def _load_json(text: str) -> list[StudentData]:
    data = json.loads(text)

    if isinstance(data, dict):
        return [cast(StudentData, data)]

    if isinstance(data, list):
        return cast(list[StudentData], data)

    raise ValueError("JSON має містити список або словник")


@singledispatch
def load_students(source: Any) -> list[StudentData]:
    raise TypeError(f"Непідтримуваний тип даних: {type(source)!r}")


@load_students.register
def _(source: str) -> list[StudentData]:
    text = source.strip()

    if text.startswith("[") or text.startswith("{"):
        return _load_json(text)

    if "\n" in text and "," in text:
        return _load_csv(text)

    path = Path(source)

    if path.suffix.lower() == ".csv":
        return _load_csv(path.read_text(encoding="utf-8"))

    return _load_json(path.read_text(encoding="utf-8"))


@load_students.register
def _(source: Path) -> list[StudentData]:
    if source.suffix.lower() == ".csv":
        return _load_csv(source.read_text(encoding="utf-8"))

    return _load_json(source.read_text(encoding="utf-8"))


@load_students.register
def _(source: io.TextIOBase) -> list[StudentData]:
    text = source.read()
    filename = str(getattr(source, "name", ""))

    if Path(filename).suffix.lower() == ".csv":
        return _load_csv(text)

    return _load_json(text)


@load_students.register
def _(source: list) -> list[StudentData]:
    if not all(isinstance(item, dict) for item in source):
        raise ValueError("Очікується список словників")

    return cast(list[StudentData], source)
