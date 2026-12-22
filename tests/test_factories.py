import pytest

from financecli import factories as f


@pytest.mark.parametrize("minimum, expected", [(0, 3), (300, 2), (2000, 0)])
def test_amount_filter(data, minimum, expected):
    assert len(f.create_amount_filter(minimum)(data)) == expected


def test_category_ignores_case(data):
    assert len(f.create_category_filter("продукты")(data)) == 1


def test_date_range_includes_borders(data):
    flt = f.create_date_range_filter("2026-11-10", "2026-11-12")
    assert len(flt(data)) == 2


def test_create_pipeline(data):
    flt = f.create_pipeline([f.create_amount_filter(200),
                             f.create_category_filter("продукты")])
    assert flt(data) == [data[1]]


def test_totals(data):
    assert f.balance(data) == 600
    assert f.average_expense(data) == 200
    assert f.expenses(data)("транспорт") == 100


def test_average_of_empty_is_zero():
    assert f.average_expense([]) == 0.0
