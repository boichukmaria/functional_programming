from collections.abc import Callable
from copy import deepcopy

import pytest

from core import (
    Order,
    compose,
    get_order_ids,
    make_multiplier,
    make_processor,
    order_subtotal,
    process_orders_pure,
    stamp_total,
    with_total,
)

DiscountFn = Callable[[float], float]
TaxFn = Callable[[float], float]


@pytest.fixture
def sample_orders() -> list[Order]:
    return [
        {"id": 1, "items": [{"price": 50.0, "qty": 2}], "paid": True},
        {"id": 2, "items": [{"price": 20.0, "qty": 2}], "paid": True},
        {"id": 3, "items": [{"price": 150.0, "qty": 1}], "paid": False},
        {"id": 4, "items": [{"price": 75.0, "qty": 2}], "paid": True},
    ]


def test_referential_transparency(sample_orders: list[Order]) -> None:
    args = {"min_total": 100.0, "discount": 0.1, "tax_rate": 0.2}
    r1 = process_orders_pure(sample_orders, **args)
    r2 = process_orders_pure(sample_orders, **args)
    assert r1 == r2


def test_no_mutation(sample_orders: list[Order]) -> None:
    original = deepcopy(sample_orders)
    process_orders_pure(sample_orders, min_total=0.0, discount=0.0, tax_rate=0.0)
    assert sample_orders == original


def test_callable_policies(sample_orders: list[Order]) -> None:
    accept = lambda s: s >= 50.0
    apply_discount: DiscountFn = lambda s: s * 0.9
    apply_tax: TaxFn = lambda s: s * 1.2
    processor = make_processor(
        accept=accept,
        apply_discount=apply_discount,
        apply_tax=apply_tax,
    )
    result = processor(sample_orders)
    assert result["count"] == 2
    assert result["revenue"] == pytest.approx(270.0)


def test_additional_exercises(sample_orders: list[Order]) -> None:
    assert order_subtotal(sample_orders[0]) == pytest.approx(100.0)
    updated = with_total(sample_orders[0], 120.0)
    assert updated["total"] == pytest.approx(120.0)
    assert "total" not in sample_orders[0]
    assert stamp_total(120.0, lambda: 1700000000.0) == (120.0, 1700000000.0)
    composed = compose(lambda x: x + 10, make_multiplier(2))
    assert composed(5) == 20
    assert get_order_ids(sample_orders) == [1, 2, 3, 4]
