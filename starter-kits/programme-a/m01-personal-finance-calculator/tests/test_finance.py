"""Public tests for the Module 01 project. The assessment adds hidden tests with
different values, so a program that hardcodes these answers will fail."""

import pytest

from helpers import NEGATIVE, POSITIVE, ZERO, run, status, value


def test_01_positive_balance():
    out = run("Thandi", "15000", "5000", "2500", "1500")
    assert value(out, "Total expenses") == pytest.approx(9000)
    assert value(out, "Remaining balance") == pytest.approx(6000)
    assert value(out, "Income spent") == pytest.approx(60)
    assert status(out) == POSITIVE


def test_02_zero_balance():
    out = run("Sipho", "8000", "4000", "3000", "1000")
    assert value(out, "Remaining balance") == pytest.approx(0)
    assert status(out) == ZERO


def test_03_negative_balance():
    out = run("Lerato", "6000", "4500", "2000", "900")
    assert value(out, "Remaining balance") == pytest.approx(-1400)
    assert status(out) == NEGATIVE


def test_04_zero_income_does_not_crash():
    out = run("Ayesha", "0", "100", "50", "25")
    assert value(out, "Income spent") == pytest.approx(0)
    assert status(out) == NEGATIVE


def test_05_negative_income_is_rejected_and_asked_again():
    out = run("Pieter", "-500", "12000", "4000", "2000", "1000")
    assert "invalid" in out.lower()
    assert value(out, "Remaining balance") == pytest.approx(5000)


def test_06_negative_expense_is_rejected_and_asked_again():
    out = run("Nomvula", "10000", "-1", "3000", "2000", "1000")
    assert "invalid" in out.lower()
    assert value(out, "Total expenses") == pytest.approx(6000)


def test_07_decimal_amounts():
    out = run("Kagiso", "12345.67", "4000.50", "2500.25", "999.99")
    assert value(out, "Total expenses") == pytest.approx(7500.74, abs=0.01)
    assert value(out, "Remaining balance") == pytest.approx(4844.93, abs=0.01)


def test_08_large_values():
    out = run("Fatima", "2500000", "750000", "125000", "98000")
    assert value(out, "Total expenses") == pytest.approx(973000)
    assert value(out, "Remaining balance") == pytest.approx(1527000)


def test_09_empty_name_is_asked_again():
    out = run("", "Johan", "9000", "3000", "2000", "1000")
    assert "Johan" in out
    assert value(out, "Remaining balance") == pytest.approx(3000)


def test_10_non_numerical_expense_is_explained():
    out = run("Zanele", "9000", "three thousand", "3000", "2000", "1000")
    assert "invalid" in out.lower()
    assert value(out, "Total expenses") == pytest.approx(6000)
