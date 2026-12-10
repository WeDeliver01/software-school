import pytest


def test_03_create_valid_product(system):
    p = system.create_product("P-1", "Claw hammer", 189.00, 10)
    assert p.stock == 10
    assert system.get_product("P-1").name == "Claw hammer"


def test_04_add_positive_stock(stocked):
    stocked.add_stock("P-1", 5)
    assert stocked.get_product("P-1").stock == 15


def test_05_add_negative_stock_rejected(stocked):
    with pytest.raises(ValueError):
        stocked.add_stock("P-1", -3)
    assert stocked.get_product("P-1").stock == 10


def test_09_restart_restores_data(stocked, data_dir):
    from services.business_system import BusinessSystem
    stocked.record_sale("C-101", [("P-1", 2)])
    stocked.save()
    again = BusinessSystem(data_dir)
    assert again.get_customer("C-101").email == "thandi@example.test"
    assert again.get_product("P-1").stock == 8
    assert again.sales_report()["transactions"] == 1
