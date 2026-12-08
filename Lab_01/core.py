from collections.abc import Callable, Iterable
from typing import TypedDict, TypeVar

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


class Item(TypedDict):
    price: float
    qty: int


class Order(TypedDict, total=False):
    id: int
    items: list[Item]
    paid: bool
    total: float


class ProcessedOrder(TypedDict):
    id: int
    items: list[Item]
    paid: bool
    total: float


class ProcessingResult(TypedDict):
    count: int
    revenue: float
    orders: list[ProcessedOrder]


FilterFn = Callable[[float], bool]
DiscountFn = Callable[[float], float]
TaxFn = Callable[[float], float]
NowFn = Callable[[], float]


def order_subtotal(order: Order) -> float:
    """Обчислює проміжну суму замовлення без зміни вхідних даних."""
    return sum(item["price"] * item["qty"] for item in order["items"])


def with_total(order: Order, total: float) -> ProcessedOrder:
    """Повертає новий словник замовлення з доданим полем total."""
    return {
        "id": order["id"],
        "items": [
            {"price": item["price"], "qty": item["qty"]} for item in order["items"]
        ],
        "paid": order["paid"],
        "total": total,
    }


def filter_paid_orders(orders: Iterable[Order]) -> list[Order]:
    """Повертає новий список лише оплачених замовлень."""
    return [order for order in orders if order["paid"]]


def calc_discounted_total(subtotal: float, discount: float, tax_rate: float) -> float:
    """Обчислює підсумкову суму зі знижкою та податком за явно переданими ставками."""
    discounted = subtotal * (1.0 - discount)
    return discounted * (1.0 + tax_rate)


def process_orders_pure(
    orders: Iterable[Order],
    *,
    min_total: float,
    discount: float,
    tax_rate: float,
) -> ProcessingResult:
    """Чиста функція обробки замовлень без глобального стану, мутацій та I/O."""
    qualified: list[ProcessedOrder] = []
    revenue = 0.0

    for order in filter_paid_orders(orders):
        subtotal = order_subtotal(order)
        if subtotal < min_total:
            continue
        total = calc_discounted_total(subtotal, discount, tax_rate)
        qualified.append(with_total(order, total))
        revenue += total

    return {
        "count": len(qualified),
        "revenue": revenue,
        "orders": qualified,
    }


def make_processor(
    *,
    accept: FilterFn,
    apply_discount: DiscountFn,
    apply_tax: TaxFn,
) -> Callable[[Iterable[Order]], ProcessingResult]:
    """Фабрика процесора замовлень із параметризованими політиками через Callable."""

    def process(orders: Iterable[Order]) -> ProcessingResult:
        qualified: list[ProcessedOrder] = []
        revenue = 0.0

        for order in filter_paid_orders(orders):
            subtotal = order_subtotal(order)
            if not accept(subtotal):
                continue
            total = apply_tax(apply_discount(subtotal))
            qualified.append(with_total(order, total))
            revenue += total

        return {
            "count": len(qualified),
            "revenue": revenue,
            "orders": qualified,
        }

    return process


def stamp_total(total: float, now: NowFn) -> tuple[float, float]:
    """Повертає пару (сума, мітка часу) із зовнішнім постачальником часу."""
    return total, now()


def compose(f: Callable[[B], C], g: Callable[[A], B]) -> Callable[[A], C]:
    """Композиція двох функцій: compose(f, g)(x) == f(g(x))."""
    return lambda x: f(g(x))


def make_multiplier(k: int) -> Callable[[int], int]:
    """Фабрика множників на задане ціле число k."""
    return lambda x: k * x


def get_order_ids(orders: Iterable[Order]) -> list[int]:
    """Повертає новий список ідентифікаторів замовлень без мутацій."""
    return [order["id"] for order in orders]
