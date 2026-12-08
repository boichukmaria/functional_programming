"""Тести чистого ядра обробки замовлень."""

from copy import deepcopy
from typing import Callable, Iterable

import pytest

from core import (
    Order,
    compose,
    increment_values,
    make_multiplier,
    make_processor,
    order_subtotal,
    process_orders_pure,
    with_total,
)


@pytest.fixture
def sample_orders() -> list[Order]:
    return [
        {
            "id": 1,
            "items": [
                {"price": 80.0, "qty": 1},
                {"price": 20.0, "qty": 2},
            ],
            "paid": True,
        },
        {
            "id": 2,
            "items": [{"price": 50.0, "qty": 1}],
            "paid": True,
        },
        {
            "id": 3,
            "items": [{"price": 150.0, "qty": 1}],
            "paid": False,
        },
    ]


def test_referential_transparency(sample_orders: list[Order]) -> None:
    args = {"min_total": 100.0, "discount": 0.1, "tax_rate": 0.2}
    first_result = process_orders_pure(sample_orders, **args)
    second_result = process_orders_pure(sample_orders, **args)

    assert first_result == second_result


def test_no_mutation(sample_orders: list[Order]) -> None:
    original = deepcopy(sample_orders)

    process_orders_pure(
        sample_orders,
        min_total=0.0,
        discount=0.0,
        tax_rate=0.0,
    )

    assert sample_orders == original


def test_paid_orders_and_total_calculation(
    sample_orders: list[Order],
) -> None:
    result = process_orders_pure(
        sample_orders,
        min_total=100.0,
        discount=0.1,
        tax_rate=0.2,
    )

    assert result["count"] == 1
    assert result["orders"][0]["id"] == 1
    assert result["orders"][0]["total"] == pytest.approx(129.6)
    assert result["revenue"] == pytest.approx(129.6)


def test_callable_policies(sample_orders: list[Order]) -> None:
    discount_policy: Callable[[float], float] = lambda subtotal: subtotal * 0.9
    tax_policy: Callable[[float], float] = lambda subtotal: subtotal * 1.2
    filter_policy: Callable[[float], bool] = lambda subtotal: subtotal >= 50.0

    processor = make_processor(
        accept=filter_policy,
        apply_discount=discount_policy,
        apply_tax=tax_policy,
    )
    result = processor(sample_orders)

    assert result["count"] == 2
    assert result["revenue"] == pytest.approx(183.6)
    assert [order["id"] for order in result["orders"]] == [1, 2]
