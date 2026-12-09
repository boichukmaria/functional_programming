from dataclasses import FrozenInstanceError

import pytest

from core import add_item, add_tag, change_payment_status, subtotal
from model import Item, Order, make_meta


@pytest.fixture
def sample_order() -> Order:
    return Order(
        id=1,
        paid=False,
        items=(
            Item("A1", 50.0, 2),
            Item("B2", 20.0, 1),
        ),
        tags=frozenset({"priority"}),
        meta=make_meta(source="website", campaign="winter"),
    )


def test_subtotal(sample_order: Order) -> None:
    assert subtotal(sample_order) == 120.0


def test_add_item(sample_order: Order) -> None:
    new_order = add_item(sample_order, Item("C3", 15.0, 2))

    assert new_order is not sample_order
    assert len(new_order.items) == 3
    assert len(sample_order.items) == 2
    assert subtotal(new_order) == 150.0


def test_add_tag(sample_order: Order) -> None:
    new_order = add_tag(sample_order, "vip")

    assert "vip" in new_order.tags
    assert "vip" not in sample_order.tags
    assert new_order is not sample_order


def test_change_payment_status(sample_order: Order) -> None:
    new_order = change_payment_status(sample_order, True)

    assert new_order.paid is True
    assert sample_order.paid is False
    assert new_order is not sample_order


def test_no_mutation(sample_order: Order) -> None:
    original_items = sample_order.items
    original_tags = sample_order.tags
    original_paid = sample_order.paid
    original_meta = dict(sample_order.meta)

    add_item(sample_order, Item("X1", 5.0, 1))
    add_tag(sample_order, "vip")
    change_payment_status(sample_order, True)

    assert sample_order.items == original_items
    assert sample_order.tags == original_tags
    assert sample_order.paid == original_paid
    assert dict(sample_order.meta) == original_meta


def test_mappingproxy_is_read_only(sample_order: Order) -> None:
    with pytest.raises(TypeError):
        sample_order.meta["source"] = "changed"  # type: ignore[index]


def test_mappingproxy_uses_copy() -> None:
    source = {"source": "website"}
    meta = make_meta(**source)

    source["source"] = "changed"

    assert meta["source"] == "website"


def test_item_is_hashable() -> None:
    item = Item("A1", 50.0, 2)

    items_set = {item}

    assert item in items_set


def test_order_hashability_limitation(sample_order: Order) -> None:
    with pytest.raises(TypeError):
        hash(sample_order)


def test_frozen_item() -> None:
    item = Item("A1", 50.0, 2)

    with pytest.raises(FrozenInstanceError):
        item.price = 100.0  # type: ignore[misc]


def test_frozen_order() -> None:
    order = Order(
        id=1,
        paid=False,
        items=(),
        tags=frozenset(),
        meta=make_meta(),
    )

    with pytest.raises(FrozenInstanceError):
        order.paid = True  # type: ignore[misc]
