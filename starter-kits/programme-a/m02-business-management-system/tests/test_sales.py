import pytest


def test_06_sell_available_stock(stocked):
    t = stocked.record_sale("C-101", [("P-1", 3)])
    assert t.calculate_total() == pytest.approx(567.00)
    assert stocked.get_product("P-1").stock == 7


def test_07_sell_more_than_available_rejected(stocked):
    with pytest.raises(ValueError):
        stocked.record_sale("C-101", [("P-1", 11)])
    assert stocked.get_product("P-1").stock == 10


def test_08_multi_product_total(stocked):
    t = stocked.record_sale("C-101", [("P-1", 2), ("P-2", 4)])
    assert t.calculate_total() == pytest.approx(2 * 189 + 4 * 89)


def test_12_sales_report(stocked):
    stocked.record_sale("C-101", [("P-1", 2)])
    stocked.record_sale("C-101", [("P-1", 1), ("P-2", 10)])
    report = stocked.sales_report()
    assert report["transactions"] == 2
    assert report["units_sold"] == 13
    assert report["revenue"] == pytest.approx(3 * 189 + 10 * 89)
    assert report["by_product"]["P-2"]["units"] == 10
