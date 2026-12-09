from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping


@dataclass(frozen=True, slots=True)
class Item:
    sku: str
    price: float
    qty: int


@dataclass(frozen=True, slots=True)
class Order:
    id: int
    paid: bool
    items: tuple[Item, ...]
    tags: frozenset[str]
    meta: Mapping[str, str]


def make_meta(**kwargs: str) -> Mapping[str, str]:
    base = dict(kwargs)
    return MappingProxyType(base)
