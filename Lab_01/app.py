"""Оболонка програми: демонстраційні дані та виведення результату."""

from typing import Iterable

from core import Order, ProcessResult, process_orders_pure


def render_report(result: ProcessResult) -> None:
    """Виводить звіт; функція належить до оболонки побічних ефектів."""
    for order in result["orders"]:
        print("Оброблено замовлення:", order["id"], "Сума:", order["total"])
    print("Кількість замовлень:", result["count"])
    print("Загальний дохід:", result["revenue"])


def run(orders: Iterable[Order]) -> None:
    """Запускає чисте ядро та передає результат функції звіту."""
    result = process_orders_pure(
        orders,
        min_total=100.0,
        discount=0.1,
        tax_rate=0.2,
    )
    render_report(result)


if __name__ == "__main__":
    sample_orders: list[Order] = [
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
    run(sample_orders)
