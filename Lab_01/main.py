"""Головний файл програми для обробки замовлень інтернет-магазину."""

from core import Order, ProcessResult, process_orders_pure


def render_report(result: ProcessResult) -> None:
    """Виводить звіт про оброблені замовлення."""
    print("=" * 55)
    print("ОБРОБКА ЗАМОВЛЕНЬ ІНТЕРНЕТ-МАГАЗИНУ")
    print("=" * 55)

    if not result["orders"]:
        print("Немає замовлень, які відповідають умовам.")
    else:
        for order in result["orders"]:
            print(f"\nЗамовлення №{order['id']}")
            print(f"Оплачене: {'Так' if order['paid'] else 'Ні'}")
            print("Товари:")

            for item in order["items"]:
                print(
                    f"  Ціна: {item['price']:.2f} грн, "
                    f"кількість: {item['qty']}"
                )

            print(f"Загальна сума: {order['total']:.2f} грн")

    print("\n" + "-" * 55)
    print(f"Кількість оброблених замовлень: {result['count']}")
    print(f"Загальний дохід: {result['revenue']:.2f} грн")
    print("=" * 55)


def main() -> None:
    """Створює приклади замовлень і запускає їх обробку."""
    orders: list[Order] = [
        {
            "id": 1,
            "items": [
                {"price": 250.0, "qty": 2},
                {"price": 100.0, "qty": 1},
            ],
            "paid": True,
        },
        {
            "id": 2,
            "items": [
                {"price": 50.0, "qty": 1},
                {"price": 80.0, "qty": 2},
            ],
            "paid": True,
        },
        {
            "id": 3,
            "items": [
                {"price": 500.0, "qty": 1},
            ],
            "paid": False,
        },
    ]

    result = process_orders_pure(
        orders,
        min_total=100.0,
        discount=0.1,
        tax_rate=0.2,
    )

    render_report(result)


if __name__ == "__main__":
    main()