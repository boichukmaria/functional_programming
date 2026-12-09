from core import add_item, add_tag, change_payment_status, subtotal
from model import Item, Order, make_meta


def main() -> None:
    order = Order(
        id=1,
        paid=False,
        items=(
            Item("A1", 50.0, 2),
            Item("B2", 20.0, 1),
        ),
        tags=frozenset({"priority"}),
        meta=make_meta(
            source="website",
            campaign="winter",
        ),
    )

    print("Початкове замовлення:")
    print(order)
    print("Сума замовлення:", subtotal(order))

    updated_order = add_item(
        order,
        Item("C3", 15.0, 2),
    )

    updated_order = add_tag(updated_order, "vip")
    updated_order = change_payment_status(updated_order, True)

    print("\nОновлене замовлення:")
    print(updated_order)
    print("Нова сума замовлення:", subtotal(updated_order))

    print("\nПочаткове замовлення не змінилося:")
    print(order)


if __name__ == "__main__":
    main()
