from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol, TypeAlias

Number: TypeAlias = int | float

Operator: TypeAlias = Literal["+", "-", "*", "/"]


@dataclass(frozen=True)
class Num:
    value: Number


@dataclass(frozen=True)
class Add:
    left: Expr
    right: Expr
    op: Literal["+"] = "+"


@dataclass(frozen=True)
class Sub:
    left: Expr
    right: Expr
    op: Literal["-"] = "-"


@dataclass(frozen=True)
class Mul:
    left: Expr
    right: Expr
    op: Literal["*"] = "*"


@dataclass(frozen=True)
class Div:
    left: Expr
    right: Expr
    op: Literal["/"] = "/"


Expr: TypeAlias = Num | Add | Sub | Mul | Div


class SupportsBinary(Protocol):
    @property
    def op(self) -> Operator: ...

    @property
    def left(self) -> Expr: ...

    @property
    def right(self) -> Expr: ...
