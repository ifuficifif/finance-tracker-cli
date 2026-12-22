# Отчёт: трекер личных финансов

## 1. Титульная часть
Проект finance-cli. Предметная область: личные финансы. Автор: Герасимов Вадим. Группа: ИТ-1. Репозиторий: https://github.com/ifuficif/finance-tracker-cli

## 2. Предметная область
Программа читает транзакции (сумма, категория, дата, тип income/expense) из JSON или CSV,
отбирает нужные и считает доходы, расходы, баланс, среднюю трату и расходы по категориям.
Помогает увидеть, на что уходят деньги.

## 3. Архитектура
        main.py          CLI
        profiling.py     профилирование
        src/financecli/  factories, decorators, analyzers, pipeline, logger.py
        tests/  data/  examples/

Поток: загрузка (FinanceTracker) -> фильтры-замыкания (Pipeline) -> итоги -> сохранение.
Декораторы: count_calls, log_calls, measure_time (новый).

## 4. Результаты тестирования
    .......................                                                  [100%]
    23 passed in 0.09s
    Name                                       Stmts   Miss  Cover
    --------------------------------------------------------------
    main.py                                       74      5    93%
    src/financecli/__init__.py                     4      0   100%
    src/financecli/analyzers/__init__.py           2      0   100%
    src/financecli/analyzers/analyzer.py          55      3    95%
    src/financecli/decorators/__init__.py          2      0   100%
    src/financecli/decorators/tools.py            32      3    91%
    src/financecli/factories/__init__.py           2      0   100%
    src/financecli/factories/transformers.py      57      0   100%
    src/financecli/logger.py                      20      0   100%
    src/financecli/pipeline/__init__.py            2      0   100%
    src/financecli/pipeline/processor.py          18      0   100%
    --------------------------------------------------------------
    TOTAL                                        268     11    96%

## 5. Результаты профилирования
    режим process: 0.1008 с
    режим analyze: 0.0410 с
    режим stats: 0.0406 с
             2380020 function calls (1980044 primitive calls) in 0.544 seconds
    
       Ordered by: cumulative time
       List reduced from 191 to 8 due to restriction <8>
    
       ncalls  tottime  percall  cumtime  percall filename:lineno(function)
            1    0.001    0.001    0.544    0.544 main.py:107(main)
            1    0.000    0.000    0.542    0.542 main.py:66(run)
            1    0.002    0.002    0.445    0.445 __init__.py:183(dumps)
            1    0.038    0.038    0.443    0.443 encoder.py:183(encode)
       399781    0.064    0.000    0.400    0.000 encoder.py:414(_iterencode)
    799755/399781    0.180    0.000    0.336    0.000 encoder.py:334(_iterencode_dict)
       399543    0.088    0.000    0.264    0.000 encoder.py:278(_iterencode_list)
            1    0.001    0.001    0.076    0.076 analyzer.py:67(from_file)
    
    
    по категориям: было 0.1528 с, стало 0.0032 с
    фильтр категории: 0.0029 с

Основное время режима process уходит на json.dumps (запись всех транзакций).
Выполненная оптимизация: расходы по категориям считаются за один проход
(expenses_by_category) вместо прохода на каждую категорию; замеры «было/стало» выше.
Дальше можно убрать indent при больших объёмах и не логировать весь список в log_calls.

## 6. Выводы
Получилась модульная CLI-утилита с тестами и логированием. Можно улучшить:
хранить суммы в Decimal, добавить pyproject.toml и GitHub Actions.
