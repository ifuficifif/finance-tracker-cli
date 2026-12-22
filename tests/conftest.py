"""Общие фикстуры."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "src")]


@pytest.fixture
def data():
    keys = ("amount", "category", "date", "type")
    rows = [(1000.0, "зарплата", "2026-11-05", "income"),
            (300.0, "Продукты", "2026-11-10", "expense"),
            (100.0, "транспорт", "2026-11-12", "expense")]
    return [dict(zip(keys, row)) for row in rows]
