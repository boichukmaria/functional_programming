import pytest

from decorators import timed


def test_timed_uses_clock_and_logger() -> None:
    ticks = [0.0, 0.012345]
    logs: list[str] = []

    def fake_clock() -> float:
        return ticks.pop(0)

    def fake_logger(message: str) -> None:
        logs.append(message)

    @timed(
        "work",
        unit="ms",
        logger=fake_logger,
        clock=fake_clock,
    )
    def work(x: int) -> int:
        """Calculate square."""
        return x * x

    assert work(5) == 25
    assert any("work took 12.345 ms" in msg for msg in logs)


def test_timed_preserves_metadata() -> None:
    @timed()
    def example() -> int:
        """Example function."""
        return 10

    assert example.__name__ == "example"
    assert example.__doc__ == "Example function."
    assert hasattr(example, "__wrapped__")


def test_timed_logs_when_exception_occurs() -> None:
    ticks = [0.0, 0.005]
    logs: list[str] = []

    def fake_clock() -> float:
        return ticks.pop(0)

    @timed(
        "failing",
        logger=logs.append,
        clock=fake_clock,
    )
    def failing() -> None:
        raise ValueError("error")

    with pytest.raises(ValueError):
        failing()

    assert len(logs) == 1
