from core import process_orders_pure


def render_report(result: dict[str, object]) -> None:
    orders = result["orders"]
    if isinstance(orders, list):
        for o in orders:
            print("Processed:", o["id"], "total:", o["total"])
    print("Revenue:", result["revenue"])


def run(orders):
    result = process_orders_pure(orders, min_total=100, discount=0.1, tax_rate=0.2)
    render_report(result)