# Лабораторна робота №1. Основи функціонального програмування у Python

## Варіант №1: Обробка замовлень інтернет-магазину

### Опис роботи
Реалізовано чисте функціональне ядро (`core.py`) без глобального стану, мутацій вхідних даних та I/O, параметризоване через `Callable`, а також оболонку вводу/виводу (`app.py`).

### Структура проєкту
- `core.py` — чисті функції, фабрика `make_processor`, `stamp_total`, `compose`, `make_multiplier`, `get_order_ids`.
- `app.py` — оболонка I/O (`render_report`, `run`, `run_configured`).
- `tests/test_core.py` — модульні тести (`pytest`).
- `conftest.py` — додавання кореневої директорії до `sys.path` для запуску `pytest`.
- `requirements.txt` — залежності (`pytest`, `mypy`, `black`, `ruff`).

### Запуск
```bash
pip install -r requirements.txt
pytest
mypy core.py app.py tests/test_core.py conftest.py
ruff check .
black --check .
python app.py