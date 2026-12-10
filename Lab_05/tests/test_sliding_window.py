import pytest

from streams import moving_average, sliding_window


def test_sliding_window_basic() -> None:
    assert list(sliding_window([1, 2, 3, 4], 3)) == [
        (1, 2, 3),
        (2, 3, 4),
    ]


def test_sliding_window_size_two() -> None:
    assert list(sliding_window([1, 2, 3, 4], 2)) == [
        (1, 2),
        (2, 3),
        (3, 4),
    ]


def test_sliding_window_larger_than_source() -> None:
    assert list(sliding_window([1, 2], 3)) == []


def test_sliding_window_empty_source() -> None:
    assert list(sliding_window([], 2)) == []


def test_sliding_window_invalid_size() -> None:
    with pytest.raises(ValueError):
        list(sliding_window([1, 2, 3], 0))


def test_moving_average_basic() -> None:
    result = list(moving_average([1.0, 2.0, 3.0, 4.0], 2))

    assert result == [1.5, 2.5, 3.5]


def test_moving_average_empty_source() -> None:
    assert list(moving_average([], 2)) == []


def test_moving_average_invalid_size() -> None:
    with pytest.raises(ValueError):
        list(moving_average([1.0, 2.0], -1))
