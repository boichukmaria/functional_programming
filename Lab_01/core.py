"""Чисте ядро обробки замовлень інтернет-магазину (варіант 1)."""

from typing import Callable, Iterable, TypeVar, TypedDict


class Item(TypedDict):
    price: float
    qty: int


class Order(TypedDict):
    id: int
    items: list[Item]
    paid: bool


class ProcessedOrder(Order):
    total: float


class ProcessResult(TypedDict):
    count: int
    revenue: float
    orders: list[ProcessedOrder]


DiscountFn = Callable[[float], float]
TaxFn = Callable[[float], float]
FilterFn = Callable[[float], bool]

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


def order_subtotal(order: Order) -> float:
    """Обчислює суму товарів у замовленні до знижки та податку."""
    return sum(item["price"] * item["qty"] for item in order["items"])


def with_total(order: Order, total: float) -> ProcessedOrder:
    """Повертає новий запис замовлення з підсумковою сумою."""
    return {**order, "total": total}


def calculate_order_total(
    subtotal: float,
    apply_discount: DiscountFn,
    apply_tax: TaxFn,
) -> float:
    """Послідовно застосовує передані політики знижки та податку."""
    return apply_tax(apply_discount(subtotal))


def process_orders_pure(
    orders: Iterable[Order],
    *,
    min_total: float,
    discount: float,
    tax_rate: float,
) -> ProcessResult:
    """Обробляє оплачені замовлення без I/O та зміни вхідних даних."""

    def accept(subtotal: float) -> bool:
        return subtotal >= min_total

    def apply_discount(subtotal: float) -> float:
        return subtotal * (1 - discount)

    def apply_tax(subtotal: float) -> float:
        return subtotal * (1 + tax_rate)

    processor = make_processor(
        accept=accept,
        apply_discount=apply_discount,
        apply_tax=apply_tax,
    )
    return processor(orders)


def make_processor(
    *,
    accept: FilterFn,
    apply_discount: DiscountFn,
    apply_tax: TaxFn,
) -> Callable[[Iterable[Order]], ProcessResult]:
    """Створює обробник замовлень із заданими функціональними політиками."""

    def process(orders: Iterable[Order]) -> ProcessResult:
        qualified: list[ProcessedOrder] = []

        for order in orders:
            if not order["paid"]:
                continue

            subtotal = order_subtotal(order)