from itertools import islice

from streams import (
    drop,
    dropwhile_values,
    fib_stream,
    moving_average,
    prefix_accumulate,
    sliding_window,
    take,
    takewhile_values,
)


def main() -> None:
    print("Лабораторна робота №5")
    print("Варіант №1 — Потік чисел Фібоначчі")
    print("-" * 45)

    # 1. Перші 10 чисел Фібоначчі
    print("\n1. Перші 10 чисел Фібоначчі:")
    print(take(10, fib_stream()))

    # 2. Пропуск перших m чисел і отримання наступних n
    m = 5
    n = 8

    print(f"\n2. Пропускаємо перші {m} чисел і беремо наступні {n}:")
    sequence = drop(m, fib_stream())
    print(take(n, sequence))

    # 3. Ковзні вікна
    print("\n3. Ковзні вікна розміром 3:")
    windows = sliding_window(take(7, fib_stream()), 3)
    print(list(windows))

    # 4. Рухоме середнє
    print("\n4. Рухоме середнє для вікна розміром 3:")
    averages = moving_average(take(7, fib_stream()), 3)
    print(list(averages))

    # 5. Накопичені суми
    print("\n5. Накопичені суми перших 7 чисел Фібоначчі:")
    sums = prefix_accumulate(take(7, fib_stream()))
    print(list(sums))

    # 6. Використання islice
    print("\n6. Наступні 5 чисел після перших 10:")
    sequence = islice(fib_stream(), 10, 15)
    print(list(sequence))

    # 7. Використання takewhile
    print("\n7. Числа Фібоначчі, менші за 50:")
    small_numbers = takewhile_values(
        lambda number: number < 50,
        fib_stream(),
    )
    print(list(small_numbers))

    # 8. Використання dropwhile
    print("\n8. Пропускаємо числа Фібоначчі, менші за 10:")
    large_numbers = dropwhile_values(
        lambda number: number < 10,
        fib_stream(),
    )
    print(take(5, large_numbers))


if __name__ == "__main__":
    main()
