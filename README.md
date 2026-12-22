# finance-cli

Трекер личных финансов: учёт доходов и расходов, фильтры, баланс, статистика по категориям.
Автор: Герасимов Вадим. Группа: ИТ-1. Репозиторий: https://github.com/ifuficif/finance-tracker-cli

## Структура
    main.py          CLI
    profiling.py     профилирование
    src/financecli/  factories, decorators, analyzers, pipeline, logger.py
    tests/  data/  examples/

## Запуск (Python 3.10+, из корня проекта)
    python main.py -i data/transactions.json --mode process --category продукты
    python main.py -i data/transactions.json --mode analyze --min-amount 2000
    python main.py -i data/transactions.json --mode stats --start 2026-11-01 --end 2026-11-30
    python main.py -i data/transactions.json -v

## Входной файл (.json или .csv с теми же полями)
    [{"amount": 3500.0, "category": "продукты", "date": "2026-11-10", "type": "expense"}]

## Аргументы
| Аргумент | Назначение | По умолчанию |
|---|---|---|
| -i, --input | входной файл (обязателен) | нет |
| -o, --output | файл результата | data/output.json |
| -m, --mode | process, analyze, stats | process |
| --category | категория | нет |
| --min-amount | минимальная сумма | нет |
| --start, --end | период ГГГГ-ММ-ДД | нет |
| -v, --verbose | уровень DEBUG | выкл. |

Коды выхода: 0 успех, 1 ошибка чтения, 2 ошибка записи или аргументов, 3 неверный формат.
Лог: data/app.log.

## Тесты и профилирование
    pip install -r requirements.txt
    pytest tests/ -v
    coverage run --source=src,main -m pytest tests/
    coverage report
    python profiling.py
