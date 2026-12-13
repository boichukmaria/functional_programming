from model import Add, Div, Expr, Mul, Num, Sub


def render(expr: Expr) -> str:
    match expr:
        case Num(value=value):
            return str(value)
        case Add(left=left, right=right):
            return f"({render(left)} + {render(right)})"
        case Sub(left=left, right=right):
            return f"({render(left)} - {render(right)})"
        case Mul(left=left, right=right):
            return f"({render(left)} * {render(right)})"
        case Div(left=left, right=right):
            return f"({render(left)} / {render(right)})"
