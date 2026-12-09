import pytest

from algorithms import (
    tribonacci_iter,
    tribonacci_memo,
    tribonacci_recursive,
)


def test_tribonacci_base_cases() -> None:
    assert tribonacci_memo(0) == 0
    assert tribonacci_memo(1) == 0
    assert tribonacci_memo(2) == 1


def test_tribonacci_first_values() -> None:
    expected = [0, 0, 1, 1, 2, 4, 7, 13, 24, 44]

    assert [tribonacci_memo(n) for n in range(10)] == expected


def test_tribonacci_iter_matches_memo() -> None:
    for n in range(36):
        assert tribonacci_iter(n) == tribonacci_memo(n)


def test_tribonacci_recursive_matches_memo() -> None:
    for n in range(15):
        assert tribonacci_recursive(n) == tribonacci_memo(n)


def test_tribonacci_negative() -> None:
    with pytest.raises(ValueError):
        tribonacci_recursive(-1)

    with pytest.raises(ValueError):
        tribonacci_memo(-1)

    with pytest.raises(ValueError):
        tribonacci_iter(-1)


def test_tribonacci_cache_clear() -> None:
    tribonacci_memo.cache_clear()

    assert tribonacci_memo(10) == 81
    assert tribonacci_memo.cache_info().currsize > 0

    tribonacci_memo.cache_clear()

    assert tribonacci_memo.cache_info().currsize == 0


def test_tribonacci_larger_values() -> None:
    assert tribonacci_memo(20) == tribonacci_iter(20)
    assert tribonacci_memo(30) == tribonacci_iter(30)
    assert tribonacci_memo(35) == tribonacci_iter(35)
