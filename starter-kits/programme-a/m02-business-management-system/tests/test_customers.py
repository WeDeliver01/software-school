import pytest


def test_01_register_valid_customer(system):
    c = system.register_customer("C-101", "Thandi Dlamini", "thandi@example.test")
    assert c.customer_id == "C-101"
    assert system.get_customer("C-101").name == "Thandi Dlamini"


def test_02_duplicate_customer_id_rejected(system):
    system.register_customer("C-101", "Thandi Dlamini", "thandi@example.test")
    with pytest.raises(ValueError):
        system.register_customer("C-101", "Someone Else", "else@example.test")


def test_10_search_existing_customer(stocked):
    stocked.register_customer("C-102", "Sipho Nkosi", "sipho@example.test")
    found = stocked.search_customers("nkosi")
    assert [c.customer_id for c in found] == ["C-102"]


def test_11_search_missing_customer(stocked):
    assert stocked.search_customers("nobody") == []
    assert stocked.get_customer("C-999") is None
