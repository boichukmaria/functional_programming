from collections.abc import Callable


def make_counter(start: int = 0) -> Callable[[], int]:
    value = start

    def inc() -> int:
        nonlocal value
        value += 1
        return value

    return inc


def make_logger(
    prefix: str,
    sink: Callable[[str], None] = print,
) -> Callable[[str], None]:
    def log(message: str) -> None:
        sink(f"[{prefix}] {message}")

    return log
