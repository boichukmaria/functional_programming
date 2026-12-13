from evaluator import eval_expr, fold_constants
from model import Add, Div, Mul, Num, Sub
from pretty import render


def main() -> None:
    # (10 + 5) * 2
    expression = Mul(
        Add(Num(10), Num(5)),
        Num(2),
    )

    print("Початковий вираз:")
    print(render(expression))

    print("\nРезультат обчислення:")
    print(eval_expr(expression))

    simplified = fold_constants(expression)

    print("\nПісля згортання констант:")
    print(render(simplified))

    print("\nРезультат після згортання:")
    print(eval_expr(simplified))

    # Приклад з відніманням і діленням
    second_expression = Div(
        Sub(Num(20), Num(5)),
        Num(3),
    )

    print("\nДругий вираз:")
    print(render(second_expression))
    print("Результат:", eval_expr(second_expression))


if __name__ == "__main__":
    main()
