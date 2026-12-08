from copy import deepcopy
from typing import Callable

import pytest

from core import (
    compose,
    make_multiplier,
    make_processor,
    new_list_without_mutation,
    order_subtotal,
    process_orders_pure,
    stamp_total,
    with_total,
)


@pytest.fixture
def sample_orders():
    return [
        {"id": 1, "items": [{"price": 50.0, "qty": 2}], "paid": True},
        {"id": 2, "items": [{"price": 20.0, "qty": 1}], "paid": True},
        {"id": 3, "items": [{"price": 200.0, "qty": 1}], "paid": False},
    ]


def test_referential_transparency(sample_orders):
    args = dict(min_total=100, discount=0.1, tax_rate=0.2)
    r1 = process_orders_pure(sample_orders, **args)
    r2 = process_orders_pure(sample_orders, **args)
    assert r1 == r2


def test_no_mutation(sample_orders):
    original = deepcopy(sample_orders)
    process_orders_pure(sample_orders, min_total=0, discount=0.0, tax_rate=0.0)
    assert sample_orders == original


def test_callable_policies(sample_orders):
    DiscountFn = Callable[[float], float]
    TaxFn = Callable[[float], float]
    accept = lambda s: s >= 50
    apply_discount: DiscountFn = lambda s: s * 0.9
    apply_tax: TaxFn = lambda s: s * 1.2
    processor = make_processor(
        accept=accept,
        apply_discount=apply_discount,
        apply_tax=apply_tax,
    )
    result = processor(sample_orders)
    assert result["revenue"] == pytest.approx(108.0)


def test_extra_exercises(sample_orders):
    assert order_subtotal(sample_orders[0]) == 100.0
    updated = with_total(sample_orders[0], 120.0)
    assert updated["total"] == 120.0
    assert "total" not in sample_orders[0]
    assert stamp_total(100.0, lambda: 1.0) == (100.0, 1.0)
    assert compose(lambda x: x + 1, make_multiplier(2))(5) == 11
    assert new_list_without_mutation([-2, 0, 3, 5]) == [3, 5]