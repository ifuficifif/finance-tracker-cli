"""Декораторы для функций обработки задач."""

import functools
from typing import Any, Callable
import logging
import time

logger = logging.getLogger(__name__)

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Выводит в консоль имя функции, аргументы и результат каждого вызова."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        try:
            result = func(*args, **kwargs)
            logger.debug("%s выполнено, аргументы: %s, результат: %s",
                         func.__qualname__, (args, kwargs), result)
        except Exception as e:
            logger.debug("%s завершено с %r",
                         func.__qualname__, e)
            raise
        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Считает вызовы функции, счётчик доступен как атрибут call_count."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper

def measure_time(func: Callable[..., Any]) -> Callable[..., Any]:
    """Считает время выполнения"""

    @functools.wraps(func)
    def wrapper (*args: Any, **kwargs: Any) -> Any:

        start_time = time.perf_counter()
        try :
            return func(*args, **kwargs)
        finally:
            finally_time = time.perf_counter() - start_time
            logger.info("выполнено за %.5f с", finally_time)

    return wrapper

