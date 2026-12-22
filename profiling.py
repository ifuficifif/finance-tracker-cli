"""Профилирование: cProfile, timeit, сравнение режимов."""
import cProfile
import json
import pstats
import sys
import tempfile
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import main  # noqa: E402
from financecli import factories as f  # noqa: E402

CATS = [f"категория{i}" for i in range(50)]
DATA = [{"amount": float(i % 900), "category": CATS[i % 50],
         "date": "2026-11-10", "type": "expense"} for i in range(20000)]

with tempfile.TemporaryDirectory() as tmp:
    src, out = Path(tmp, "in.json"), Path(tmp, "out.json")
    src.write_text(json.dumps(DATA), encoding="utf-8")
    argv = ["-i", str(src), "-o", str(out), "--min-amount", "1", "-m"]
    main.setup_logging = lambda *a: None
    main.logger.disabled = True
    for mode in ("process", "analyze", "stats"):
        t = timeit.timeit(lambda: main.main(argv + [mode]), number=10) / 10
        print(f"режим {mode}: {t:.4f} с")
    profile = cProfile.Profile()
    profile.runcall(main.main, argv + ["process"])
    pstats.Stats(profile, stream=sys.stdout).strip_dirs().sort_stats(
        "cumulative").print_stats(8)

old = timeit.timeit(lambda: [f.expenses(DATA)(c) for c in CATS], number=3) / 3
new = timeit.timeit(lambda: f.expenses_by_category(DATA), number=3) / 3
print(f"по категориям: было {old:.4f} с, стало {new:.4f} с")
flt = f.create_category_filter(CATS[0])
t = timeit.timeit(lambda: flt(DATA), number=50) / 50
print(f"фильтр категории: {t:.4f} с")
