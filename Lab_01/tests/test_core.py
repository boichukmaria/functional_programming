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


@pytest.fixture
def sample_orders() -> list[Order]:
    return [
        {
            "id": 1,
            "items": [{"price": 50.0, "qty": 2}],
            "paid": True,
        },  # subtotal = 100.0
        {
            "id": 2,
            "items": [{"price": 20.0, "qty": 2}],
            "paid": True,
        },  # subtotal = 40.0
        {
            "id": 3,
            "items": [{"price": 150.0, "qty": 1}],
            "paid": False,
        },  # unpaid = 150.0
        {
            "id": 4,
            "items": [{"price": 75.0, "qty": 2}],
            "paid": True,
        },  # subtotal = 150.0
    ]


def test_referential_transparency(sample_orders: list[Order]) -> None:
    params = {"min_total": 100.0, "discount": 0.1, "tax_rate": 0.2}
    res_1 = process_orders_pure(sample_orders, **params)
    res_2 = process_orders_pure(sample_orders, **params)

    assert res_1 == res_2
    assert res_1["count"] == 2
    assert res_1["revenue"] == pytest.approx(270.0)


def test_no_mutation(sample_orders: list[Order]) -> None:
    snapshot = deepcopy(sample_orders)

    result = process_orders_pure(
        sample_orders,
        min_total=0.0,
        discount=0.1,
        tax_rate=0.2,
    )

    assert sample_orders == snapshot
    assert all("total" not in order for order in sample_orders)
    assert len(result["orders"]) == 3


def test_callable_policies(sample_orders: list[Order]) -> None:
    processor = make_processor(
        accept=lambda subtotal: subtotal >= 50.0,
        apply_discount=lambda subtotal: subtotal * 0.9,
        apply_tax=lambda discounted: discounted * 1.2,
    )

    result = processor(sample_orders)

    assert result["count"] == 2
    assert [o["id"] for o in result["orders"]] == [1, 4]
    assert result["orders"][0]["total"] == pytest.approx(108.0)
    assert result["orders"][1]["total"] == pytest.approx(162.0)
    assert result["revenue"] == pytest.approx(270.0)


def test_helpers_and_additional_exercises(sample_orders: list[Order]) -> None:
    assert order_subtotal(sample_orders[0]) == pytest.approx(100.0)

    updated = with_total(sample_orders[0], 120.0)
    assert updated["total"] == pytest.approx(120.0)
    assert "total" not in sample_orders[0]

    assert stamp_total(120.0, lambda: 1700000000.0) == (120.0, 1700000000.0)

    double = make_multiplier(2)
    add_ten = lambda x: x + 10
    composed = compose(add_ten, double)
    assert composed(5) == 20

    assert get_order_ids(sample_orders) == [1, 2, 3, 4]
