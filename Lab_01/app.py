from core import Order, ProcessingResult, make_processor, process_orders_pure


def render_report(result: ProcessingResult) -> None:
    """Ізольований вивід результатів обробки замовлень."""
    for order in result["orders"]:
        print(f"Processed order #{order['id']}: total={order['total']:.2f}")
    print(f"Total orders: {result['count']}, Revenue: {result['revenue']:.2f}")


def run(orders: list[Order]) -> ProcessingResult:
    """Запускає чисте ядро та передає результат у функцію звіту."""
    result = process_orders_pure(
        orders,
        min_total=100.0,
        discount=0.1,
        tax_rate=0.2,
    )
    render_report(result)
    return result


def run_configured(orders: list[Order]) -> ProcessingResult:
    """Приклад запуску з кастомними політиками через make_processor."""
    processor = make_processor(
        accept=lambda subtotal: subtotal >= 100.0,
        apply_discount=lambda subtotal: subtotal * 0.9,
        apply_tax=lambda discounted: discounted * 1.2,
    )
    result = processor(orders)
    render_report(result)
    return result


if __name__ == "__main__":
    sample_orders: list[Order] = [
        {"id": 1, "items": [{"price": 60.0, "qty": 2}], "paid": True},
        {"id": 2, "items": [{"price": 30.0, "qty": 1}], "paid": True},
        {"id": 3, "items": [{"price": 200.0, "qty": 1}], "paid": False},
    ]
    run(sample_orders)
