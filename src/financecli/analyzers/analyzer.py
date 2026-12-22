"""Класс анализатор FinanaceTracker"""

from ..factories import Finance, FinanceFilter
from pathlib import Path
import json
import csv

class FinanceTracker:

    def __init__(self, finance: list[Finance]) -> None:

        self.finance = finance

    def __len__(self) -> int:

        return len(self.finance)

    def __str__(self) -> str:

        return str(self.finance)

    def __call__(self, function: FinanceFilter) -> list[Finance]:

        self.finance = function(self.finance)
        return self.finance

    def __iter__(self):

        return iter(self.finance)

    @staticmethod
    def _validate(item: dict) -> Finance:
        """Проверяет транзакцию и приводит сумму к float."""
        keys = ("amount", "category", "date", "type")
        if not isinstance(item, dict) or any(item.get(k) is None for k in keys):
            raise ValueError(f"неполная транзакция: {item}")
        if item["type"] not in ("income", "expense"):
            raise ValueError(f"неизвестный тип: {item['type']}")
        try:
            amount = float(item["amount"])
        except TypeError as error:
            raise ValueError(f"неверная сумма: {item['amount']}") from error
        return Finance(item, amount=amount)

    @classmethod
    def from_json(cls, path: Path ) -> "FinanceTracker":
        """Создаёт трекер из JSON-файла."""
        file_path = Path(path).expanduser().resolve()
        content = file_path.read_text(encoding='utf-8')
        if not content.strip():
            return cls([])
        data = json.loads(content)
        if not isinstance(data, list):
            raise ValueError("ожидается список транзакций")
        return cls([cls._validate(item) for item in data])

    @classmethod
    def from_csv(cls, path: Path) -> "FinanceTracker":
        """Создаёт трекер из CSV-файла."""
        file_path = Path(path).expanduser().resolve()
        with file_path.open(mode='r', encoding='utf-8', newline='') as f:
            data = csv.DictReader(f)
            finances = []
            for row in data:
                finances.append(cls._validate(row))
        return cls(finances)


    @classmethod
    def from_file(cls, path: Path) -> "FinanceTracker":
        """Выбирает загрузчик по расширению (.json или .csv)."""
        suffix = Path(path).suffix.lower()
        if suffix == ".json":
            return cls.from_json(path)
        if suffix == ".csv":
            return cls.from_csv(path)
        raise ValueError(
            f"Неподдерживаемый формат файла: {suffix or '(нет расширения)'}"
        )
