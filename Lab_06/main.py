from closures import make_counter, make_logger
from decorators import cached, timed


def main() -> None:
    logger = make_logger("MONITOR")
    counter = make_counter()

    @cached(ttl=10.0)
    @timed("sum_of_squares", unit="ms", logger=logger)
    def sum_of_squares(n: int) -> int:
        if n < 0:
            raise ValueError("n must be non-negative")

        number = counter()
        logger(f"Calculation number: {number}")

        return sum(i * i for i in range(1, n + 1))

    print("First call:")
    print(sum_of_squares(10000))

    print("\nSecond call (cache):")
    print(sum_of_squares(10000))

    print("\nPoint cache invalidation:")
    removed = sum_of_squares.cache_invalidate(lambda args, kwargs: args == (10000,))
    print(f"Removed entries: {removed}")

    print("\nThird call:")
    print(sum_of_squares(10000))

    print("\nFull cache clearing:")
    sum_of_squares.cache_clear()
    print(sum_of_squares(10000))


if __name__ == "__main__":
    main()
