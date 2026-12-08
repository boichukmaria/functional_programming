from typing import Callable, Dict, Iterable, List, TypedDict, TypeVar


class Item(TypedDict):
    price: float
    qty: int


class Order(TypedDict, total=False):
    id: int
    items: List[Item]
    paid: bool
    total: float


SubtotalFn = Callable[[float], float]
DiscountFn = Callable[[float], float]
TaxFn = Callable[[float], float]
FilterFn = Callable[[float], bool]
NowFn = Callable[[], float]

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


def order_subtotal(order: Order) -> float:
    return sum(it["price"] * it["qty"] for it in order["items"])


def with_total(order: Order, total: float) -> Order:
    return {**order, "total": total}


def process_orders_pure(
    orders: Iterable[Order],
    *,
    min_total: float,
    discount: float,
    tax_rate: float,
) -> Dict[str, object]:
    paid = (o for o in orders if o["paid"])
    qualified = []
    revenue = 0.0
    for o in paid:
        subtotal = order_subtotal(o)
        if subtotal < min_total:
            continue
        total = subtotal * (1 - discount)
        total = total * (1 + tax_rate)
        new_o = with_total(o, total)
        qualified.append(new_o)
        revenue += total
    return {"count": len(qualified), "revenue": revenue, "orders": qualified}


def make_processor(
    *,
    accept: FilterFn,
    apply_discount: DiscountFn,
    apply_tax: TaxFn,
) -> Callable[[list[Order]], dict[str, object]]:
    def process(orders: list[Order]) -> dict[str, object]:
        qualified = []
        revenue = 0.0
        for o in orders:
            if not o["paid"]:
                continue
            subtotal = order_subtotal(o)
            if not accept(subtotal):
                continue
            total = apply_tax(apply_discount(subtotal))
            qualified.append(with_total(o, total))
            revenue += total
        return {"count": len(qualified), "revenue": revenue, "orders": qualified}

    return process


def stamp_total(total: float, now: NowFn) -> tuple[float, float]:
    return total, now()


def compose(f: Callable[[B], C], g: Callable[[A], B]) -> Callable[[A], C]:
    return lambda x: f(g(x))


def make_multiplier(k: int) -> Callable[[int], int]:
    return lambda x: k * x


def new_list_without_mutation(values: Iterable[int]) -> list[int]:
    return [x for x in values if x > 0]