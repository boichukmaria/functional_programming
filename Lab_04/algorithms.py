from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache
from random import choice


def quicksort(xs: list[int]) -> list[int]:
    """Повертає відсортовану копію списку за допомогою рекурсії."""
    if len(xs) <= 1:
        return xs[:]

    pivot = choice(xs)

    left = [x for x in xs if x < pivot]
    middle = [x for x in xs if x == pivot]
    right = [x for x in xs if x > pivot]

    return quicksort(left) + middle + quicksort(right)


@dataclass(slots=True)
class Node:
    """Вузол бінарного дерева."""

    key: int
    left: Node | None = None
    right: Node | None = None


def preorder(tree: Node | None) -> Iterator[int]:
    """Рекурсивний обхід: корінь, ліве піддерево, праве піддерево."""
    if tree is None:
        return

    yield tree.key
    yield from preorder(tree.left)
    yield from preorder(tree.right)


def inorder(tree: Node | None) -> Iterator[int]:
    """Рекурсивний обхід: ліве піддерево, корінь, праве піддерево."""
    if tree is None:
        return

    yield from inorder(tree.left)
    yield tree.key
    yield from inorder(tree.right)


def postorder(tree: Node | None) -> Iterator[int]:
    """Рекурсивний обхід: ліве піддерево, праве піддерево, корінь."""
    if tree is None:
        return

    yield from postorder(tree.left)
    yield from postorder(tree.right)
    yield tree.key


def bfs_level_order(tree: Node | None) -> list[int]:
    """Ітеративний обхід дерева в ширину."""
    if tree is None:
        return []

    queue: deque[Node] = deque([tree])
    result: list[int] = []

    while queue:
        node = queue.popleft()
        result.append(node.key)

        if node.left is not None:
            queue.append(node.left)

        if node.right is not None:
            queue.append(node.right)

    return result


def dfs_preorder_iter(tree: Node | None) -> list[int]:
    """Ітеративний обхід дерева в глибину."""
    if tree is None:
        return []

    stack = [tree]
    result: list[int] = []

    while stack:
        node = stack.pop()
        result.append(node.key)

        if node.right is not None:
            stack.append(node.right)

        if node.left is not None:
            stack.append(node.left)

    return result


@lru_cache(maxsize=None)
def fib(n: int) -> int:
    """Рекурсивне обчислення числа Фібоначчі з мемоізацією."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    if n < 2:
        return n

    return fib(n - 1) + fib(n - 2)


def fib_iter(n: int) -> int:
    """Ітеративне обчислення числа Фібоначчі."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a


def tribonacci_recursive(n: int) -> int:
    """Наївне рекурсивне обчислення числа Трібоначчі без кешу."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    if n == 0 or n == 1:
        return 0

    if n == 2:
        return 1

    return (
        tribonacci_recursive(n - 1)
        + tribonacci_recursive(n - 2)
        + tribonacci_recursive(n - 3)
    )


@lru_cache(maxsize=None)
def tribonacci_memo(n: int) -> int:
    """Рекурсивне обчислення числа Трібоначчі з мемоізацією."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    if n == 0 or n == 1:
        return 0

    if n == 2:
        return 1

    return tribonacci_memo(n - 1) + tribonacci_memo(n - 2) + tribonacci_memo(n - 3)


def tribonacci_iter(n: int) -> int:
    """Ітеративне обчислення числа Трібоначчі."""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    if n == 0 or n == 1:
        return 0

    if n == 2:
        return 1

    a, b, c = 0, 0, 1

    for _ in range(3, n + 1):
        a, b, c = b, c, a + b + c

    return c
