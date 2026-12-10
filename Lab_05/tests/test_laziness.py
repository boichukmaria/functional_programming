from collections.abc import Iterator
from itertools import count

from streams import drop, fib_stream, sliding_window, take


def test_take_reads_only_requested_elements() -> None:
    calls = 0

    def source() -> Iterator[int]:
        nonlocal calls

        for number in count():
            calls += 1
            yield number

    result = take(5, source())

    assert result == [0, 1, 2, 3, 4]
    assert calls == 5


def test_drop_reads_only_skipped_elements() -> None:
    calls = 0

    def source() -> Iterator[int]:
        nonlocal calls

        for number in count():
            calls += 1
            yield number

    sequence = drop(5, source())

    assert calls == 5
    assert next(sequence) == 5
    assert calls == 6


def test_fibonacci_stream_is_lazy() -> None:
    sequence = fib_stream()

    assert next(sequence) == 0
    assert next(sequence) == 1
    assert next(sequence) == 1


def test_sliding_window_reads_on_demand() -> None:
    calls = 0

    def source() -> Iterator[int]:
        nonlocal calls

        for number in count(1):
            calls += 1
            yield number

    windows = sliding_window(source(), 3)

    assert calls == 0
    assert next(windows) == (1, 2, 3)
    assert calls == 3

    assert next(windows) == (2, 3, 4)
    assert calls == 4
