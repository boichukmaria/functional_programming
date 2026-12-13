from operator import attrgetter, itemgetter, methodcaller
from pathlib import Path

from core import clean_and_rank
from loaders import load_students
from models import StudentRank


def main() -> None:
    data_path = Path("sample_data.json")

    print("РЕЙТИНГ СТУДЕНТІВ")
    print("-" * 40)

    students = clean_and_rank(data_path, top=3)

    print("\nТоп-3 студентів:")
    for student in students:
        print(
            f"{student['name']} | "
            f"Вік: {student['age']} | "
            f"Група: {student['group']} | "
            f"Бал: {student['score']}"
        )

    print("\nЗавантаження даних через singledispatch:")
    loaded = load_students(data_path)
    print(f"Кількість завантажених записів: {len(loaded)}")

    print("\nСортування за допомогою operator:")
    print(sorted(students, key=itemgetter("name")))

    names = [" alice ", " bob ", " carol "]
    normalize_name = methodcaller("title")
    print([normalize_name(name.strip()) for name in names])

    print("\nПорівняння об'єктів StudentRank:")
    ranked_students = [
        StudentRank("Alice", 19, "КН-11", 8.5),
        StudentRank("Bob", 20, "КН-12", 9.2),
        StudentRank("Carol", 18, "КН-11", 7.8),
    ]

    print("Сортування за рейтингом:")
    print(sorted(ranked_students, reverse=True))

    print("\nСтудент із найбільшим балом:")
    print(max(ranked_students, key=attrgetter("score")))


if __name__ == "__main__":
    main()
