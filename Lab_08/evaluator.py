from __future__ import annotations

from model import (
    Add,
    Div,
    Expr,
    Mul,
    Num,
    Number,
    Operator,
    Sub,
    SupportsBinary,
)


def calculate(op: Operator, left: Number, right: Number) -> Number:
    match op:
        case "+":
            return left + right
        case "-":
            return left - right
        case "*":
            return left * right
        case "/":
            if right == 0:
                raise ZeroDivisionError("Ділення на нуль неможливе")
            return left / right


def eval_binary(node: SupportsBinary) -> Number:
    left = eval_expr(node.left)
    right = eval_expr(node.right)

    return calculate(node.op, left, right)


def eval_expr(expr: Expr) -> Number:
    match expr:
        case Num(value=value):
            return value
        case Add():
            return eval_binary(expr)
        case Sub():
            return eval_binary(expr)
        case Mul():
            return eval_binary(expr)
        case Div():
            return eval_binary(expr)


def make_binary(op: Operator, left: Expr, right: Expr) -> Expr:
    match op:
        case "+":
            return Add(left, right)
        case "-":
            return Sub(left, right)
        case "*":
            return Mul(left, right)
        case "/":
            return Div(left, right)


def fold_binary(
    op: Operator,
    left: Expr,
    right: Expr,
) -> Expr:
    match (left, right):
        case (Num(value=left_value), Num(value=right_value)):
            return Num(calculate(op, left_value, right_value))
        case _:
            return make_binary(op, left, right)


def fold_constants(expr: Expr) -> Expr:
    match expr:
        case Num():
            return expr
        case Add(left=left, right=right):
            return fold_binary(
                "+",
                fold_constants(left),
                fold_constants(right),
            )
        case Sub(left=left, right=right):
            return fold_binary(
                "-",
                fold_constants(left),
                fold_constants(right),
            )
        case Mul(left=left, right=right):
            return fold_binary(
                "*",
                fold_constants(left),
                fold_constants(right),
            )
        case Div(left=left, right=right):
            return fold_binary(
                "/",
                fold_constants(left),
                fold_constants(right),
            )
