import json
import sqlite3
from collections import defaultdict
from datetime import date

import pytest

from bizseed import Options, build_all
from bizseed.cli import main
from bizseed.generate import generate


@pytest.fixture(scope="module")
def built():
    return build_all(Options())


def test_same_seed_same_data():
    a, _ = generate(Options(seed=7, months=3))
    b, _ = generate(Options(seed=7, months=3))
    assert a == b


def test_different_seed_different_data():
    a, _ = generate(Options(seed=7, months=3))
    b, _ = generate(Options(seed=8, months=3))
    assert a["sales"] != b["sales"]


def test_ids_unique(built):
    tables, _, _ = built
    for name, rows in tables.items():
        ids = [r["id"] for r in rows]
        assert len(ids) == len(set(ids)), name


def test_stock_ledger_matches_counts(built):
    tables, _, _ = built
    totals = defaultdict(int)
    for m in tables["stock_movements"]:
        totals[(m["product_id"], m["branch"])] += m["quantity"]
    for c in tables["stock_counts"]:
        assert totals[(c["product_id"], c["branch"])] == c["system_quantity"]
        assert c["system_quantity"] >= 0


def test_sale_totals_equal_lines(built):
    tables, _, _ = built
    lines = defaultdict(int)
    for ln in tables["sale_lines"]:
        assert ln["line_total_cents"] == ln["quantity"] * ln["unit_price_cents"]
        lines[ln["sale_id"]] += ln["line_total_cents"]
    for s in tables["sales"]:
        assert s["total_cents"] == lines[s["id"]]


def test_invoice_payments_add_up(built):
    tables, _, _ = built
    paid = defaultdict(int)
    for p in tables["payments"]:
        paid[p["invoice_id"]] += p["amount_cents"]
    as_of = date(2026, 3, 31)
    for inv in tables["invoices"]:
        assert inv["paid_cents"] == paid[inv["id"]]
        assert inv["paid_cents"] <= inv["total_cents"]
        if inv["status"] == "paid":
            assert inv["paid_cents"] == inv["total_cents"]
        if inv["status"] == "overdue":
            assert date.fromisoformat(inv["due_on"]) < as_of


def test_emails_are_reserved_domain(built):
    tables, _, _ = built
    for name in ("customers", "staff", "suppliers"):
        for r in tables[name]:
            assert r["email"].lower().endswith(".example.test") or \
                r["email"].lower().endswith("@example.test")


def test_practice_scenarios_are_planted(built):
    tables, answers, _ = built
    kinds = {a["type"] for a in answers}
    assert {"misrouted_delivery", "shrinkage", "missing_supplier", "below_reorder",
            "duplicate_expense", "outlier_expense", "duplicate_customer",
            "late_fee_invoices"} <= kinds
    misrouted = next(a for a in answers if a["type"] == "misrouted_delivery")
    note = next(d for d in tables["delivery_notes"] if d["number"] == misrouted["delivery_note"])
    assert note["recorded_branch"] == "Main" and note["signed_branch"] == "Pinetown"
    for a in answers:
        if a["type"] == "below_reorder":
            levels = a["stock"].values()
            assert min(levels) <= a["reorder_level"]


def test_no_scenarios_means_clean_counts():
    tables, answers = generate(Options(months=3, scenario_file=None))
    assert all(c["system_quantity"] == c["counted_quantity"] for c in tables["stock_counts"])
    assert all(a["type"] == "late_fee_invoices" for a in answers)


def test_messages_reference_real_records(built):
    tables, _, _ = built
    invoices = {i["number"] for i in tables["invoices"]}
    skus = {p["sku"] for p in tables["products"]}
    for m in tables["support_messages"]:
        refs = m["references"]
        if "invoice" in refs:
            assert refs["invoice"] in invoices
        if "sku" in refs:
            assert refs["sku"] in skus


def test_documents_have_access_levels(built):
    _, _, docs = built
    levels = {d.access_level for d in docs}
    assert levels == {"all_staff", "managers", "payroll"}
    assert all(d.markdown().startswith("---\nid: ") for d in docs)


def test_cli_writes_sqlite_with_constraints(tmp_path):
    out = tmp_path / "data"
    assert main(["--out", str(out), "--months", "2", "--formats", "sqlite,documents",
                 "--answers", str(tmp_path / "answers.json")]) == 0
    con = sqlite3.connect(out / "bizseed.sqlite")
    assert con.execute("select count(*) from businesses").fetchone()[0] == 3
    con.execute("PRAGMA foreign_keys = ON")
    assert con.execute("PRAGMA foreign_key_check").fetchall() == []
    assert json.loads((tmp_path / "answers.json").read_text())
    assert (out / "documents" / "manifest.json").exists()
