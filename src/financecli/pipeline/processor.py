"""Класс-конвейер"""

from ..decorators import log_calls, count_calls, measure_time
import logging

logger = logging.getLogger(__name__)

class Pipeline():

    def __init__(self, filters):
        self.filters = filters

    def __len__(self):
        return len(self.filters)

    def __iter__(self):
        return iter(self.filters)

    @count_calls
    @log_calls
    @measure_time
    def line(self, finances: list) -> list:

        """Применяет фильтры по очереди."""
        for step in self.filters:
            finances = step(finances)
            logger.debug("после фильтра осталось: %d", len(finances))
        return finances
