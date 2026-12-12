import functools
import threading
import time
from collections.abc import Callable
from typing import Any, Literal, ParamSpec, Protocol, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")
R_co = TypeVar("R_co")

CacheKey = tuple[tuple[Any, ...], tuple[tuple[str, Any], ...]]


class CachedFunction(Protocol[P, R_co]):
    __name__: str
    __doc__: str | None
    __wrapped__: Callable[P, R_co]

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R_co: ...

    def cache_clear(self) -> None: ...

    def cache_invalidate(
        self,
        predicate: Callable[[tuple[Any, ...], dict[str, Any]], bool],
    ) -> int: ...


def make_key(
    args: tuple[Any, ...],
    kwargs: dict[str, Any],
) -> CacheKey:
    return args, tuple(sorted(kwargs.items()))


def timed(
    label: str | None = None,
    *,
    unit: Literal["s", "ms", "us"] = "ms",
    logger: Callable[[str], None] = print,
    clock: Callable[[], float] = time.perf_counter,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    factor = {"s": 1.0, "ms": 1e3, "us": 1e6}[unit]

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        name = label or func.__name__

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            start = clock()

            try:
                return func(*args, **kwargs)
            finally:
                duration = (clock() - start) * factor
                logger(f"[timed] {name} took {duration:.3f} {unit}")

        return wrapper

    return decorator


def cached(
    *,
    ttl: float | None = None,
    time_fn: Callable[[], float] = time.time,
) -> Callable[[Callable[P, R]], CachedFunction[P, R]]:
    if ttl is not None and ttl < 0:
        raise ValueError("TTL must be non-negative")

    def decorator(func: Callable[P, R]) -> CachedFunction[P, R]:
        cache: dict[CacheKey, tuple[float | None, R]] = {}
        lock = threading.Lock()

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            key = make_key(args, kwargs)
            now = time_fn()

            with lock:
                if key in cache:
                    expiry, value = cache[key]

                    if expiry is None or now < expiry:
                        return value

                    del cache[key]

            value = func(*args, **kwargs)

            with lock:
                expiry = None if ttl is None else now + ttl
                cache[key] = (expiry, value)

            return value

        def cache_clear() -> None:
            with lock:
                cache.clear()

        def cache_invalidate(
            predicate: Callable[[tuple[Any, ...], dict[str, Any]], bool],
        ) -> int:
            removed = 0

            with lock:
                for key in list(cache.keys()):
                    args_key, kwargs_items = key
                    kwargs_key = dict(kwargs_items)

                    if predicate(args_key, kwargs_key):
                        del cache[key]
                        removed += 1

            return removed

        wrapper.__dict__["cache_clear"] = cache_clear
        wrapper.__dict__["cache_invalidate"] = cache_invalidate

        return cast(CachedFunction[P, R], wrapper)

    return decorator
