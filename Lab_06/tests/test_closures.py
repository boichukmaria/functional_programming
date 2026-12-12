from closures import make_counter, make_logger


def test_make_counter() -> None:
    counter = make_counter(10)

    assert counter() == 11
    assert counter() == 12
    assert counter() == 13


def test_make_counter_default() -> None:
    counter = make_counter()

    assert counter() == 1
    assert counter() == 2


def test_make_logger() -> None:
    messages: list[str] = []

    logger = make_logger("TEST", messages.append)
    logger("hello")

    assert messages == ["[TEST] hello"]
