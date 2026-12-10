from streams import drop, fib_stream, take


def test_first_10_fibonacci_numbers() -> None:
    assert take(10, fib_stream()) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_first_5_fibonacci_numbers() -> None:
    assert take(5, fib_stream()) == [0, 1, 1, 2, 3]


def test_skip_first_5_and_take_next_8() -> None:
    sequence = drop(5, fib_stream())

    assert take(8, sequence) == [5, 8, 13, 21, 34, 55, 89, 144]


def test_take_zero_fibonacci_numbers() -> None:
    assert take(0, fib_stream()) == []


def test_fibonacci_stream_is_independent() -> None:
    first = take(5, fib_stream())
    second = take(5, fib_stream())

    assert first == second
