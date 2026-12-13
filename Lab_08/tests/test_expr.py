import pytest

from evaluator import eval_expr, fold_constants
from model import Add, Div, Mul, Num, Sub
from pretty import render


def test_basic_operations() -> None:
    assert eval_expr(Num(5)) == 5
    assert eval_expr(Add(Num(2), Num(3))) == 5
    assert eval_expr(Sub(Num(7), Num(3))) == 4
    assert eval_expr(Mul(Num(2), Num(3))) == 6
    assert eval_expr(Div(Num(8), Num(2))) == 4


def test_nested_expression() -> None:
    expression = Mul(
        Add(Num(2), Num(3)),
        Sub(Num(10), Num(4)),
    )

    assert eval_expr(expression) == 30


def test_division_result() -> None:
    assert eval_expr(Div(Num(5), Num(2))) == 2.5


def test_division_by_zero() -> None:
    expression = Div(Num(10), Num(0))

    with pytest.raises(ZeroDivisionError):
        eval_expr(expression)


def test_render() -> None:
    expression = Mul(
        Add(Num(2), Num(3)),
        Num(4),
    )

    assert render(expression) == "((2 + 3) * 4)"


def test_fold_constants() -> None:
    expression = Mul(
        Add(Num(2), Num(3)),
        Num(4),
    )

    result = fold_constants(expression)

    assert result == Num(20)
    assert eval_expr(result) == 20


def test_fold_nested_expression() -> None:
    expression = Add(
        Num(2),
        Mul(Num(3), Num(4)),
    )

    result = fold_constants(expression)

    assert result == Num(14)


def test_fold_division_by_zero() -> None:
    expression = Div(Num(10), Num(0))

    with pytest.raises(ZeroDivisionError):
        fold_constants(expression)


def test_original_expression_is_unchanged() -> None:
    expression = Add(Num(2), Num(3))

    fold_constants(expression)

    assert expression == Add(Num(2), Num(3))
