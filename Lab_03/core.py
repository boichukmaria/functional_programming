from dataclasses import replace

from model import Item, Order


def add_item(order: Order, item: Item) -> Order:
    return replace(order, items=order.items + (item,))


def add_tag(order: Order, tag: str) -> Order:
    return replace(order, tags=order.tags | frozenset({tag}))


def change_payment_status(order: Order, paid: bool) -> Order:
    return replace(order, paid=paid)


def subtotal(order: Order) -> float:
    return sum(item.price * item.qty for item in order.items)
