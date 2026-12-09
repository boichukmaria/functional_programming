from collections.abc import Callable
from time import perf_counter

from algorithms import (
    tribonacci_iter,
    tribonacci_memo,
    tribonacci_recursive,
)


def measure(
    function: Callable[[int], int],
    n: int,
) -> tuple[int, float]:
    start = perf_counter()
    result = function(n)
    elapsed = perf_counter() - start

    return result, elapsed


def main() -> None:
    print("Порівняння алгоритмів обчислення чисел Трібоначчі")
    print("=" * 65)

    for n in (20, 30, 35):
        tribonacci_memo.cache_clear()

        memo_result, memo_time = measure(tribonacci_memo, n)
        iter_result, iter_time = measure(tribonacci_iter, n)

        print(f"\nn = {n}")
        print(f"Результат: {memo_result}")
        print(f"Рекурсія з мемоізацією: {memo_time:.8f} секунд")
        print(f"Ітеративна версія:       {iter_time:.8f} секунд")
        print(f"Результати збігаються: {memo_result == iter_result}")

    print("\nНаївна рекурсія без мемоізації для n = 20:")
    recursive_result, recursive_time = measure(tribonacci_recursive, 20)

    print(f"Результат: {recursive_result}")
    print(f"Час виконання: {recursive_time:.8f} секунд")

    print("\nІнформація про кеш:")
    print(tribonacci_memo.cache_info())

    tribonacci_memo.cache_clear()
    print("\nІнформація після очищення кешу:")
    print(tribonacci_memo.cache_info())


if __name__ == "__main__":
    main()
