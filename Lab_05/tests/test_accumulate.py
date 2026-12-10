import operator

from streams import prefix_accumulate


def test_accumulate_sum() -> None:
    assert list(prefix_accumulate([1, 2, 3, 4])) == [1, 3, 6, 10]


def test_accumulate_product() -> None:
    assert list(prefix_accumulate([1, 2, 3, 4], operator.mul)) == [1, 2, 6, 24]


def test_accumulate_maximum() -> None:
    assert list(prefix_accumulate([3, 1, 4, 1, 5], max)) == [3, 3, 4, 4, 5]


def test_accumulate_empty_source() -> None:
    assert list(prefix_accumulate([])) == []
