
# Лабораторна робота №7
## functools та operator

**Варіант 1 — Рейтинг студентів**

### Мета роботи
Навчитися використовувати functools та operator для побудови функціональних конвеєрів, завантаження даних і порівняння об'єктів.

### Реалізовано
- Конвеєр pipeline() на основі functools.reduce.
- Часткове застосування функцій через functools.partial.
- Обробку даних за допомогою itemgetter, attrgetter і methodcaller.
- Поліморфне завантаження JSON і CSV через singledispatch.
- Клас StudentRank із декоратором total_ordering.
- Нормалізацію даних, відбір повнолітніх студентів, сортування та Top-N.
- Автоматизовані тести pytest.

### Запуск програми
```bash
python main.py
```

### Запуск тестів
```bash
python -m pytest -v
```

### Перевірка коду
```bash
python -m black .
python -m ruff check .
python -m mypy .
```
