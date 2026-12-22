"""CLI трекера личных финансов."""
import argparse
import json
import logging
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from financecli import FinanceTracker, Pipeline, __version__  # noqa: E402
from financecli import factories as f  # noqa: E402
from financecli.logger import setup_logging  # noqa: E402

logger = logging.getLogger("financecli")


def iso_date(text: str) -> str:
    """Проверяет дату в формате ГГГГ-ММ-ДД."""
    return date.fromisoformat(text).isoformat()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    p = argparse.ArgumentParser(description="Трекер личных финансов")
    p.add_argument("-i", "--input", required=True, type=Path,
                   help="файл .json или .csv")
    p.add_argument("-o", "--output", type=Path,
                   default=Path("data/output.json"), help="файл результата")
    p.add_argument("-m", "--mode", default="process",
                   choices=("process", "analyze", "stats"), help="режим")
    p.add_argument("--category", help="оставить одну категорию")
    p.add_argument("--min-amount", type=float, help="минимальная сумма")
    p.add_argument("--start", type=iso_date, help="дата с (ГГГГ-ММ-ДД)")
    p.add_argument("--end", type=iso_date, help="дата по (ГГГГ-ММ-ДД)")
    p.add_argument("-v", "--verbose", action="store_true", help="DEBUG-лог")
    return p.parse_args(argv)


def build_filters(args: argparse.Namespace) -> list:
    """Собирает список фильтров из аргументов."""
    filters = []
    if args.category is not None:
        filters.append(f.create_category_filter(args.category))
    if args.min_amount is not None:
        filters.append(f.create_amount_filter(args.min_amount))
    if args.start or args.end:
        filters.append(f.create_date_range_filter(
            args.start or "0000-01-01", args.end or "9999-12-31"))
    return filters


def summarize(items: list) -> dict:
    """Итоги по транзакциям."""
    return {
        "count": len(items),
        "income": f.count_amount("income")(items),
        "expense": f.count_amount("expense")(items),
        "balance": f.balance(items),
        "average_expense": f.average_expense(items),
        "by_category": f.expenses_by_category(items),
    }


def run(args: argparse.Namespace) -> int:
    """Загрузка, фильтрация, подсчёт, сохранение. Возвращает код выхода."""
    try:
        tracker = FinanceTracker.from_file(args.input)
    except (json.JSONDecodeError, ValueError) as error:
        logger.error("Неверный формат %s: %s", args.input, error)
        return 3
    except OSError as error:
        logger.error("Не удалось прочитать %s: %s", args.input, error)
        return 1
    logger.info("Загружено транзакций: %d", len(tracker))
    if not len(tracker):
        logger.warning("Нет данных")

    filters = build_filters(args)
    if not filters:
        logger.warning("Фильтры не заданы")
    pipeline = Pipeline(filters)
    items = tracker(pipeline.line)

    if args.mode == "process":
        result = {"transactions": items, "summary": summarize(items)}
    elif args.mode == "analyze":
        result = {"filters_applied": len(pipeline), "size": len(tracker),
                  "summary": summarize(items)}
    else:
        result = summarize(items)

    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8")
    except OSError as error:
        logger.error("Не удалось записать %s: %s", args.output, error)
        return 2
    logger.info("Баланс: %.2f. Сохранено: %s",
                f.balance(items), args.output)
    return 0


def main(argv: list[str] | None = None) -> int:
    """Точка входа."""
    args = parse_args(argv)
    setup_logging(ROOT / "data" / "app.log", args.verbose)
    logger.info("Запуск v%s, режим %s", __version__, args.mode)
    logger.debug("Аргументы: %s", vars(args))
    return run(args)


if __name__ == "__main__":
    sys.exit(main())
