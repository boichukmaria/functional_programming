from itertools import count, islice

import pytest

from streams import drop, naturals, take


def test_take_from_naturals() -> None:
    assert take(5, naturals()) == [1, 2, 3, 4, 5]


def test_drop_from_naturals() -> None:
    sequence = drop(5, naturals())

    assert list(islice(sequence, 3)) == [6, 7, 8]


def test_take_and_drop_same_iterator() -> None:
    sequence = count(1)

    assert take(5, sequence) == [1, 2, 3, 4, 5]
    assert take(3, sequence) == [6, 7, 8]


def test_drop_zero() -> None:
    assert list(islice(drop(0, [1, 2, 3]), 3)) == [1, 2, 3]


def test_take_zero() -> None:
    assert take(0, [1, 2, 3]) == []


def test_take_negative() -> None:
    with pytest.raises(ValueError):
        take(-1, [1, 2, 3])


def test_drop_negative() -> None:
    with pytest.raises(ValueError):
        drop(-1, [1, 2, 3])
