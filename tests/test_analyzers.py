import json

import pytest

from financecli import FinanceTracker


def test_from_json(tmp_path, data):
    path = tmp_path / "a.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    assert list(FinanceTracker.from_file(path)) == data


def test_from_csv(tmp_path):
    path = tmp_path / "a.csv"
    path.write_text("amount,category,date,type\n5,a,2026-01-01,income\n",
                    encoding="utf-8")
    assert list(FinanceTracker.from_file(path))[0]["amount"] == 5.0


def test_magic_methods(data):
    tracker = FinanceTracker(data)
    assert len(tracker) == 3 and "зарплата" in str(tracker)
    tracker(lambda items: items[:1])
    assert len(tracker) == 1


@pytest.mark.parametrize("name, text", [
    ("a.json", "{}"), ("a.json", '[{"amount": 1}]'), ("a.xml", "")])
def test_bad_input(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError):
        FinanceTracker.from_file(path)


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        FinanceTracker.from_file(tmp_path / "no.json")
