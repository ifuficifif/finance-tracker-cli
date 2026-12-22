#!/bin/sh
python main.py -i data/transactions.json --mode process --category продукты
python main.py -i data/transactions.json --mode analyze --min-amount 2000
python main.py -i data/transactions.json --mode stats --start 2026-11-01 --end 2026-11-30
python main.py -i data/transactions.json -v
