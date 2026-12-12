import pytest

from decorators import cached


def test_cached_ttl_and_invalidate() -> None:
    current_time = [1000.0]
    calls = {"n": 0}

    def fake_time() -> float:
        return current_time[0]

    @cached(ttl=1.0, time_fn=fake_time)
    def calculate(x: int) -> int:
        calls["n"] += 1
        return x * 2

    assert calculate(10) == 20
    assert calculate(10) == 20
    assert calls["n"] == 1

    current_time[0] += 2.0

    assert calculate(10) == 20
    assert calls["n"] == 2

    removed = calculate.cache_invalidate(lambda args, kwargs: args == (10,))

    assert removed == 1
    assert calculate(10) == 20
    assert calls["n"] == 3


def test_cache_clear() -> None:
    calls = {"n": 0}

    @cached()
    def calculate(x: int) -> int:
        calls["n"] += 1
        return x * 2

    assert calculate(5) == 10
    assert calculate(5) == 10
    assert calls["n"] == 1

    calculate.cache_clear()

    assert calculate(5) == 10
    assert calls["n"] == 2


def test_cached_preserves_metadata() -> None:
    @cached()
    def example() -> int:
        """Example function."""
        return 10

    assert example.__name__ == "example"
    assert example.__doc__ == "Example function."
    assert hasattr(example, "__wrapped__")


def test_cached_rejects_negative_ttl() -> None:
    with pytest.raises(ValueError):
        cached(ttl=-1.0)


def test_cached_does_not_save_failed_result() -> None:
    calls = {"n": 0}

    @cached()
    def calculate() -> int:
        calls["n"] += 1

        if calls["n"] == 1:
            raise ValueError("error")

        return 42

    with pytest.raises(ValueError):
        calculate()

    assert calculate() == 42
    assert calculate() == 42
    assert calls["n"] == 2
