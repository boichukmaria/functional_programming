from collections import deque
from collections.abc import Callable, Iterable, Iterator
from itertools import accumulate, count, dropwhile, islice, takewhile


def fib_stream() -> Iterator[int]:
    """Нескінченний генератор чисел Фібоначчі."""
    a, b = 0, 1

    while True:
        yield a
        a, b = b, a + b


def naturals(start: int = 1) -> Iterator[int]:
    """Нескінченний потік натуральних чисел."""
    yield from count(start)


def take[T](n: int, it: Iterable[T]) -> list[T]:
    """Повертає перші n елементів ітерованого об'єкта."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    return list(islice(it, n))


def drop[T](n: int, it: Iterable[T]) -> Iterator[T]:
    """Пропускає перші n елементів і повертає решту."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    iterator = iter(it)
    next(islice(iterator, n, n), None)

    return iterator


def sliding_window[T](
    it: Iterable[T],
    k: int,
) -> Iterator[tuple[T, ...]]:
    """Створює ковзні вікна розміром k без матеріалізації всього потоку."""
    if k <= 0:
        raise ValueError("Розмір вікна має бути більшим за нуль")

    iterator = iter(it)
    window: deque[T] = deque(maxlen=k)

    for _ in range(k):
        try:
            window.append(next(iterator))
        except StopIteration:
            return

    yield tuple(window)

    for item in iterator:
        window.append(item)
        yield tuple(window)


def moving_average(
    it: Iterable[float],
    k: int,
) -> Iterator[float]:
    """Обчислює рухоме середнє для кожного ковзного вікна."""
    if k <= 0:
        raise ValueError("Розмір вікна має бути більшим за нуль")

    for window in sliding_window(it, k):
        yield sum(window) / k


def prefix_accumulate[T](
    it: Iterable[T],
    func: Callable[[T, T], T] | None = None,
) -> Iterator[T]:
    """Повертає накопичені результати операції."""
    return accumulate(it, func)


def takewhile_values[T](
    predicate: Callable[[T], bool],
    it: Iterable[T],
) -> Iterator[T]:
    """Повертає елементи, поки виконується умова."""
    return takewhile(predicate, it)


def dropwhile_values[T](
    predicate: Callable[[T], bool],
    it: Iterable[T],
) -> Iterator[T]:
    """Пропускає елементи, поки виконується умова."""
    return dropwhile(predicate, it)
