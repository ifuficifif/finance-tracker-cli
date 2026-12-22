# finance-cli

![Python](https://img.shields.io/badge/python-3.10%2B-blue)

Консольный трекер личных финансов: учёт доходов и расходов, фильтрация
по категории, сумме и периоду, расчёт баланса, статистика по категориям,
сохранение результата в JSON.

---
## Предметная область

Запись о транзакции — объект с полями
`amount, category, date, type`, где `type` принимает значения
`income` или `expense`.

Пример:

```json
[{"amount": 3500.0, "category": "продукты", "date": "2026-11-10", "type": "expense"}]
```

Утилита читает данные из `.json` или `.csv` с теми же полями,
пропускает их через конвейер фильтров и считает статистику:
доходы, расходы, баланс, среднюю трату и расходы по категориям.

Формат входа — структурированные записи, поэтому основной формат
хранения — JSON; `.csv` поддерживается как альтернатива.

## Структура проекта

```
finance-cli/
├── README.md
├── REPORT.md
├── requirements.txt
├── main.py                          # точка входа, разбор CLI-аргументов
├── profiling.py                     # cProfile + timeit, сравнение режимов
├── data/
│   ├── input.json                   # пример входных данных
│   ├── output.json                  # результат работы
│   └── app.log                      # журнал работы
├── src/
│   └── financecli/
│       ├── __init__.py              # реэкспорт + __version__
│       ├── logger.py                # setup_logging(): консоль + файл
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py          # разбор записей + статистика
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py             # count_calls, log_calls, measure_time
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py      # фабрики-замыкания, фильтры
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py         # FinancePipeline
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_analyzers.py
│   ├── test_factories.py
│   └── test_pipeline.py
└── examples/                        # примеры запуска
```

Поток обработки: загрузка (`FinanceTracker`) -> фильтры-замыкания
(`Pipeline`) -> итоги -> сохранение. Декораторы: `count_calls`,
`log_calls`, `measure_time`.

## Установка

Нужен Python 3.10+.

```bash
git clone https://github.com/ifuficif/finance-tracker-cli.git
cd finance-tracker-cli
pip install -r requirements.txt
```

Для запуска самой утилиты внешние пакеты не требуются.
`requirements.txt` содержит `pytest` и `coverage` для тестов и покрытия.

---
## Примеры запуска

```bash
python main.py -i data/input.json --mode process --category продукты
python main.py -i data/input.json --mode analyze --min-amount 2000
python main.py -i data/input.json --mode stats --start 2026-11-01 --end 2026-11-30
python main.py -i data/input.json -v
```

Дополнительные примеры — в каталоге `examples/`.

### Режимы

| Режим | Что делает |
|-------|-----------|
| `process` | фильтры -> пайплайн -> JSON с записями и сводкой |
| `analyze` | фильтры через анализатор: операции за период, крупные суммы |
| `stats` | сводка: доходы, расходы, баланс, категории |

## Формат входного файла

Одна запись — объект с полями `amount, category, date, type`.
Поддерживаются `.json` (массив объектов) и `.csv` с теми же полями.

Пример `.json`:

```json
[
  {"amount": 3500.0, "category": "продукты", "date": "2026-11-10", "type": "expense"},
  {"amount": 80000.0, "category": "зарплата", "date": "2026-11-05", "type": "income"},
  {"amount": 1200.0, "category": "транспорт", "date": "2026-11-11", "type": "expense"}
]
```

---

## Аргументы CLI

| Аргумент | Кор. | Тип | Обяз. | По умолчанию | Назначение |
|----------|------|-----|-------|--------------|-----------|
| `--input` | `-i` | str | да | - | входной `.json` или `.csv` файл |
| `--output` | `-o` | str | нет | `data/output.json` | выходной JSON |
| `--mode` | `-m` | choices | нет | `process` | `process` / `analyze` / `stats` |
| `--category` | - | str | нет | None | фильтр по категории |
| `--min-amount` | - | float | нет | None | минимальная сумма |
| `--start` | - | str | нет | None | начало периода (`YYYY-MM-DD`) |
| `--end` | - | str | нет | None | конец периода (`YYYY-MM-DD`) |
| `--verbose` | `-v` | флаг | нет | False | DEBUG в консоль |
| `--help` | `-h` | - | - | - | справка |

### Коды выхода

| Код | Ситуация |
|-----|----------|
| 0 | успех |
| 1 | ошибка чтения файла |
| 2 | ошибка записи результата или ошибка аргументов |
| 3 | неверный формат входных данных |

---

## Логирование

`src/financecli/logger.py` -> `setup_logging(...)`.
Журнал пишется в `data/app.log`; флаг `-v` включает уровень DEBUG
в консоли. Результаты работы режимов печатаются в stdout,
журнал — в stderr.

---

## Тестирование

```bash
pip install -r requirements.txt
pytest tests/ -v
# или без pytest:
python -m unittest discover tests -v
```

На момент отчёта: **23 passed**, покрытие **96%**.

### Покрытие кода

```bash
coverage run --source=src,main -m pytest tests/
coverage report
```

---

## Профилирование

```bash
python profiling.py
```

Скрипт замеряет режимы `process`, `analyze`, `stats`, строит `cProfile`
и сравнивает оптимизацию расходов по категориям.

Результаты из `REPORT.md`:

- `process`: **0.1008 с**
- `analyze`: **0.0410 с**
- `stats`: **0.0406 с**
- расходы по категориям: было **0.1528 с**, стало **0.0032 с**
- фильтр категории: **0.0029 с**

Основное время режима `process` уходит на `json.dumps`.
Оптимизация: расходы по категориям считаются за один проход
(`expenses_by_category`) вместо прохода на каждую категорию.

Подробности — в `REPORT.md`.

---

## Автор

- **Итоговый проект ИКМ, 1 семестр.**
- **Репозиторий:** https://github.com/ifuficif/finance-tracker-cli
- **Автор:** Герасимов Вадим, группа ИТ-1