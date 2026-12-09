import sys

from algorithms import (
    Node,
    bfs_level_order,
    dfs_preorder_iter,
    fib,
    fib_iter,
    inorder,
    postorder,
    preorder,
    quicksort,
    tribonacci_iter,
    tribonacci_memo,
)


def main() -> None:
    print("Лабораторна робота №4")
    print("Варіант №1 — Числові послідовності")
    print("=" * 50)

    numbers = [7, 2, 9, 1, 5, 2, 8]
    print("\n1. QuickSort")
    print("Початковий список:", numbers)
    print("Відсортований список:", quicksort(numbers))
    print("Оригінальний список не змінився:", numbers)

    print("\n2. Обходи бінарного дерева")
    tree = Node(
        4,
        left=Node(2, Node(1), Node(3)),
        right=Node(6, None, Node(7)),
    )

    print("Preorder:", list(preorder(tree)))
    print("Inorder:", list(inorder(tree)))
    print("Postorder:", list(postorder(tree)))
    print("BFS:", bfs_level_order(tree))
    print("DFS:", dfs_preorder_iter(tree))

    print("\n3. Числа Фібоначчі")
    print("Рекурсивна версія з кешем:", [fib(n) for n in range(10)])
    print("Ітеративна версія:", [fib_iter(n) for n in range(10)])
    print("Інформація про кеш Фібоначчі:", fib.cache_info())
    fib.cache_clear()
    print("Кеш Фібоначчі після очищення:", fib.cache_info())

    print("\n4. Числа Трібоначчі")
    print("Перші 10 чисел:", [tribonacci_memo(n) for n in range(10)])
    print("Ітеративна перевірка:", [tribonacci_iter(n) for n in range(10)])

    print("\nПорівняння для n = 20, 30, 35:")
    for n in (20, 30, 35):
        recursive_result = tribonacci_memo(n)
        iterative_result = tribonacci_iter(n)

        print(
            f"n = {n}: рекурсивна версія = {recursive_result}, "
            f"ітеративна версія = {iterative_result}"
        )

    print("\nІнформація про кеш Трібоначчі:")
    print(tribonacci_memo.cache_info())

    tribonacci_memo.cache_clear()
    print("Кеш після очищення:")
    print(tribonacci_memo.cache_info())

    print("\n5. Обмеження рекурсії")
    print("Поточний ліміт рекурсії:", sys.getrecursionlimit())


if __name__ == "__main__":
    main()
