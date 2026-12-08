from core import Order, ProcessingResult, make_processor, process_orders_pure


def render_report(result: ProcessingResult) -> None:
    for order in result["orders"]:
        print("Processed:", order["id"], "total:", order["total"])
    print("Revenue:", result["revenue"])


def run(orders: list[Order]) -> ProcessingResult:
    result = process_orders_pure(orders, min_total=100.0, discount=0.1, tax_rate=0.2)
    render_report(result)
    return result


def run_configured(orders: list[Order]) -> ProcessingResult:
    processor = make_processor(
        accept=lambda s: s >= 100.0,
        apply_discount=lambda s: s * (1.0 - 0.1),
        apply_tax=lambda s: s * (1.0 + 0.2),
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
