from collections.abc import Callable
from statistics import median
from timeit import repeat

from algorithms import tribonacci, tribonacci_iter


def measure(function: Callable[[], int]) -> float:
    """Measure average execution time in milliseconds."""
    results = repeat(function, repeat=5, number=1000)
    return median(results) * 1000 / 1000


def main() -> None:
    print("=" * 75)
    print("ПОРІВНЯННЯ ЧАСУ ОБЧИСЛЕННЯ ЧИСЕЛ ТРІБОНАЧЧІ")
    print("=" * 75)
    print(f"{'n':<10}{'Рекурсивна версія (мс)':<30}{'Ітеративна версія (мс)'}")

    for n in (20, 30, 35):

        def recursive() -> int:
            tribonacci.cache_clear()
            return tribonacci(n)

        def iterative() -> int:
            return tribonacci_iter(n)

        recursive_time = measure(recursive)
        iterative_time = measure(iterative)

        print(f"{n:<10}{recursive_time:<30.6f}{iterative_time:.6f}")

    tribonacci.cache_clear()
    tribonacci(35)

    print("\nІнформація про кеш:")
    print(tribonacci.cache_info())

    tribonacci.cache_clear()

    print("\nКеш після очищення:")
    print(tribonacci.cache_info())


if __name__ == "__main__":
    main()
