"""Фабрики замыкания """

from typing import Any, Callable

Finance = dict[str, Any]
FinanceFilter = Callable[[list[Finance]], list[Finance]]

def create_category_filter(_category: str) -> FinanceFilter:
    """Возвращает отфильтрованные данные по категории"""

    def ccf(finances: list[Finance]) -> list[Finance]:
        return ([finance for finance in finances
                 if finance["category"].lower() == _category.lower()])

    return ccf

def create_amount_filter(min_amount: float) -> FinanceFilter:
    """Возвращает отфильтрованные данные по сумме"""

    def caf(finances: list[Finance]) -> list[Finance]:
        return ([finance for finance in finances if
                 finance["amount"] >= min_amount])
    return caf

def create_date_range_filter(start: str, end: str) -> FinanceFilter:
    """Возвращает отфильтрованные данные по дате"""

    def cdrf(finances: list[Finance]) -> list[Finance]:
        return ([finance for finance in finances
                 if start <= finance["date"] <= end])

    return cdrf

def create_pipeline(filters: list) -> FinanceFilter:
    """Возвращает функцию, которая применяет по очереди фильтры"""
    def cp(finances: list[Finance]) -> list[Finance]:
        for filter in filters:
            finances = filter(finances)
        return finances
    return cp

def count_amount(operation: str) -> Callable[[list[Finance]], float]:
    """общий доход/расход"""
    def ca(finances: list[Finance]) -> float:
        result = 0.0
        for finance in finances:
            if finance["type"] == operation:
                result += finance["amount"]
        return result
    return ca

def balance(finances: list[Finance]) -> float:
    """Баланс"""
    result = 0
    for finance in finances:
        if finance["type"] == "income":
            result += finance['amount']
        else:
            result -= finance["amount"]
    return float(result)

def expenses(finances: list[Finance]) -> Callable[[str], float]:
    """расходы по категориям"""
    def exp(category: str) -> float:
        expense = 0.0
        for finance in finances:
            if category.lower() == finance["category"].lower() and finance["type"] == "expense":
                expense += finance["amount"]
        return expense
    return exp

def expenses_by_category(finances: list[Finance]) -> dict[str, float]:
    """Расходы по всем категориям за один проход."""
    totals: dict[str, float] = {}
    for item in finances:
        if item["type"] == "expense":
            name = item["category"].lower()
            totals[name] = totals.get(name, 0.0) + item["amount"]
    return totals

def average_expense(finances: list[Finance]) -> float:
    """средняя трата"""
    ae = [finance for finance in finances if finance["type"] == "expense"]
    result = 0
    for row in ae:
        result += row["amount"]
    return result / len(ae) if ae else 0.0