# Лабораторна робота №1. Основи функціонального програмування у Python

## Варіант 1. Обробка замовлень інтернет-магазину

### Що зроблено
- Реалізовано чисті функції та обробник замовлень у `core.py` без мутації вхідних даних, I/O та глобального стану.
- Додано параметризацію через `typing.Callable` та фабрику `make_processor`.
- Винесено вивід результатів в оболонку `app.py` (`render_report`, `run`).
- Додано додаткові вправи (`compose`, `make_multiplier`, `new_list_without_mutation`) та `stamp_total`.
- Написано тести у `tests/test_core.py`.

### Структура проєкту
- `README.md`
- `core.py`
- `app.py`
- `tests/test_core.py`
- `requirements.txt`

### Як запускати
```bash
pytest
mypy core.py app.py tests/test_core.py
black --check .
ruff check .