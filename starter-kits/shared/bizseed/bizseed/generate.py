"""Deterministic generator for the course's synthetic business data.

Same seed, same options, same data: every student and every test sees exactly
the same records. Planted problems (scenarios) are applied from a JSON file so
assessors can use private scenarios without changing this code.
"""

from __future__ import annotations

import json
import math
import random
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from pathlib import Path

from .profiles import (
    COMPANY_WORDS, FIRST_NAMES, LAST_NAMES, PROFILES, BusinessProfile,
)

VAT_RATE_PERCENT = 15
PRACTICE_SCENARIOS = Path(__file__).parent / "scenarios" / "practice.json"


@dataclass
class Options:
    seed: int = 42
    as_of: date = date(2026, 3, 31)
    months: int = 15
    businesses: tuple[str, ...] = ("hardware", "catering", "clothing")
    scenario_file: Path | None = PRACTICE_SCENARIOS


class _Ids:
    def __init__(self) -> None:
        self._next: dict[str, int] = {}

    def __call__(self, table: str) -> int:
        self._next[table] = self._next.get(table, 0) + 1
        return self._next[table]


def _vat(total_cents: int) -> int:
    return round(total_cents * VAT_RATE_PERCENT / (100 + VAT_RATE_PERCENT))


def _ts(day: date, rng: random.Random, start_hour: int = 8, end_hour: int = 17) -> str:
    seconds = rng.randint(start_hour * 3600, end_hour * 3600 - 1)
    return (datetime.combine(day, time()) + timedelta(seconds=seconds)).isoformat()


def load_scenarios(path: Path | None) -> list[dict]:
    if path is None:
        return []
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return list(data.get("scenarios", []))


class _BusinessSim:
    """Simulates one business day by day."""

    def __init__(self, key: str, profile: BusinessProfile, opts: Options,
                 ids: _Ids, tables: dict[str, list[dict]], scenarios: list[dict],
                 answers: list[dict]) -> None:
        self.key = key
        self.p = profile
        self.opts = opts
        self.ids = ids
        self.t = tables
        self.rng = random.Random(f"{opts.seed}:{key}")
        self.scen = [s for s in scenarios if s.get("business") == key]
        self.answers = answers
        self.start = _months_before(opts.as_of, opts.months)
        self.business_id = ids("businesses")

    # setup ---------------------------------------------------------------

    def setup(self) -> None:
        p, rng = self.p, self.rng
        self.t["businesses"].append({
            "id": self.business_id, "slug": p.slug, "name": p.name, "kind": p.kind,
            "city": p.city, "branches": "|".join(p.branches),
            "payment_terms_days": p.payment_terms_days,
            "vat_number": f"4{rng.randint(100000000, 999999999)}",
            "created_at": f"{self.start.isoformat()}T08:00:00",
        })
        self._staff()
        self._suppliers()
        self._products()
        self._customers()

    def _staff(self) -> None:
        roles = [("owner", "owner"), ("manager", "manager"), ("bookkeeper", "payroll"),
                 ("sales assistant", "staff"), ("sales assistant", "staff"),
                 ("driver", "staff")]
        self.staff_ids: list[int] = []
        for n, (role, level) in enumerate(roles, start=1):
            first, last = self.rng.choice(FIRST_NAMES), self.rng.choice(LAST_NAMES)
            sid = self.ids("staff")
            self.staff_ids.append(sid)
            self.t["staff"].append({
                "id": sid, "business_id": self.business_id, "name": f"{first} {last}",
                "email": f"{first.lower()}.{_slug(last)}{n}@{self.p.slug}.example.test",
                "role": role, "access_level": level,
            })

    def _suppliers(self) -> None:
        self.supplier_ids: list[int] = []
        for n, name in enumerate(self.p.supplier_names, start=1):
            sid = self.ids("suppliers")
            self.supplier_ids.append(sid)
            self.t["suppliers"].append({
                "id": sid, "business_id": self.business_id, "code": f"SUP-{n:02d}",
                "name": name, "email": f"orders@{_slug(name)}.example.test",
                "lead_time_days": self.rng.randint(3, 10),
                "payment_terms_days": self.rng.choice((30, 30, 60)),
            })
        self.lead_time = {r["id"]: r["lead_time_days"] for r in self.t["suppliers"]
                          if r["business_id"] == self.business_id}

    def _products(self) -> None:
        no_supplier = {s["sku"] for s in self.scen if s["type"] == "missing_supplier"}
        self.products: list[dict] = []
        goods_suppliers = [s for s in self.supplier_ids[:-1]] or self.supplier_ids
        for n, spec in enumerate(self.p.products):
            sku = f"{self.p.sku_prefix}{self.p.sku_start + n * 11}"
            supplier = None if sku in no_supplier else goods_suppliers[n % len(goods_suppliers)]
            row = {
                "id": self.ids("products"), "business_id": self.business_id, "sku": sku,
                "name": spec.name, "category": spec.category,
                "unit_price_cents": spec.price_cents, "unit_cost_cents": spec.cost_cents,
                "reorder_level": spec.reorder_level, "supplier_id": supplier,
                "stocked": spec.reorder_level > 0, "active": True,
            }
            self.t["products"].append(row)
            self.products.append(row)
            if sku in no_supplier:
                self.answers.append({"business": self.key, "type": "missing_supplier",
                                     "sku": sku, "product_id": row["id"]})
        self.weights = [spec.weekly_demand for spec in self.p.products]
        self.stock: dict[tuple[int, str], int] = {}
        self.pending: dict[tuple[int, str], date] = {}
        for prod in self.products:
            if prod["stocked"]:
                for branch in self.p.branches:
                    qty = prod["reorder_level"] * 4
                    self.stock[(prod["id"], branch)] = qty
                    self._movement(prod, branch, "opening", qty, self.start, "OPENING")

    def _customers(self) -> None:
        p, rng = self.p, self.rng
        self.customers: list[dict] = []
        self.cust_state: dict[int, dict] = {}
        span = (self.opts.as_of - self.start).days
        for n in range(p.customer_count):
            b2b = rng.random() < p.b2b_share
            first, last = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
            name = f"{last} {rng.choice(COMPANY_WORDS)}" if b2b else f"{first} {last}"
            segment = _segment(self.key, b2b, rng)
            created = self.start - timedelta(days=rng.randint(0, 400)) if rng.random() < 0.6 \
                else self.start + timedelta(days=rng.randint(0, max(1, span - 30)))
            churned = rng.random() < 0.25
            churn_day = created + timedelta(days=rng.randint(60, 500)) if churned else None
            cid = self.ids("customers")
            row = {
                "id": cid, "business_id": self.business_id, "code": f"C-{101 + n}",
                "name": name, "is_business": b2b,
                "email": f"{_slug(name).replace('-', '.')}{n}@example.test",
                "phone": f"0{rng.choice((60, 61, 71, 72, 73, 76, 79, 82, 83))}"
                         f"{rng.randint(1000000, 9999999)}",
                "city": p.city if rng.random() < 0.85 else rng.choice(
                    ("Pietermaritzburg", "Pretoria", "Stellenbosch", "Gqeberha", "Bloemfontein")),
                "segment": segment, "created_at": f"{created.isoformat()}T09:00:00",
                "archived": False,
            }
            self.t["customers"].append(row)
            self.customers.append(row)
            self.cust_state[cid] = {
                "created": created, "churn": churn_day, "b2b": b2b,
                "activity": rng.lognormvariate(0, 0.8) * (3 if b2b else 1),
                "reliability": rng.uniform(0.6, 1.0) if b2b else 1.0,
                "bad_payer": b2b and rng.random() < 0.06,
            }
        for s in self.scen:
            if s["type"] == "duplicate_customer":
                self._duplicate_customers(s)

    def _duplicate_customers(self, s: dict) -> None:
        picks = self.rng.sample(self.customers[:60], s.get("count", 3))
        for orig in picks:
            dup = dict(orig)
            dup["id"] = self.ids("customers")
            dup["code"] = f"C-{101 + len(self.customers)}"
            dup["name"] = orig["name"].upper() if self.rng.random() < 0.5 else orig["name"] + " "
            dup["email"] = orig["email"].upper()
            dup["phone"] = orig["phone"][:3] + " " + orig["phone"][3:6] + " " + orig["phone"][6:]
            self.t["customers"].append(dup)
            self.customers.append(dup)
            self.cust_state[dup["id"]] = dict(self.cust_state[orig["id"]], activity=0.0)
            self.answers.append({"business": self.key, "type": "duplicate_customer",
                                 "original": orig["code"], "duplicate": dup["code"]})

    # simulation ---------------------------------------------------------

    def run(self) -> None:
        self.setup()
        self.invoice_seq: dict[int, int] = {}
        self.sale_seq = 0
        stop_replenish = {}
        for s in self.scen:
            if s["type"] == "below_reorder":
                for sku in s["skus"]:
                    stop_replenish[sku] = self.opts.as_of - timedelta(days=s.get("days", 45))
        self.stop_replenish = stop_replenish
        day = self.start
        while day <= self.opts.as_of:
            self._deliveries(day)
            self._sales_for_day(day)
            self._replenish(day)
            if day.day == 1:
                self._monthly_expenses(day)
            if self.key == "hardware" and day.weekday() == 2 and self.rng.random() < 0.5:
                self._transfer(day)
            if self.rng.random() < 0.04:
                self._adjustment(day)
            day += timedelta(days=1)
        self._apply_stock_scenarios()
        self._stock_counts()
        for s in self.scen:
            if s["type"] == "duplicate_expense":
                self._duplicate_expense(s)
            elif s["type"] == "outlier_expense":
                self._outlier_expense(s)
        for sku, since in stop_replenish.items():
            prod = self._product(sku)
            levels = {b: self.stock[(prod["id"], b)] for b in self.p.branches}
            self.answers.append({"business": self.key, "type": "below_reorder", "sku": sku,
                                 "reorder_level": prod["reorder_level"], "stock": levels,
                                 "replenishment_stopped": since.isoformat()})
        self._overdue_answers()

    def _sales_for_day(self, day: date) -> None:
        rng, p = self.rng, self.p
        weekday = day.weekday()
        if self.key == "hardware":
            base = 0 if weekday == 6 else (14 if weekday == 5 else 24)
        elif self.key == "catering":
            base = 1.5 if weekday < 5 else 2.5
        else:
            base = 14 if weekday < 5 else 26
        season = 1 + 0.25 * math.sin((day.timetuple().tm_yday / 365) * 2 * math.pi)
        if day.month == 12:
            season *= 1.4
        count = _poisson(rng, base * season)
        active = [c for c in self.customers
                  if self.cust_state[c["id"]]["created"] <= day
                  and (self.cust_state[c["id"]]["churn"] is None
                       or day < self.cust_state[c["id"]]["churn"])
                  and self.cust_state[c["id"]]["activity"] > 0]
        weights = [self.cust_state[c["id"]]["activity"] for c in active]
        for _ in range(count):
            anonymous = self.key != "catering" and rng.random() < 0.45
            customer = None if anonymous or not active else rng.choices(active, weights)[0]
            self._sale(day, customer)

    def _sale(self, day: date, customer: dict | None) -> None:
        rng, p = self.rng, self.p
        branch = rng.choice(p.branches)
        if self.key == "clothing" and customer is not None and customer["segment"] == "Online":
            branch = "Online"
        lines: list[dict] = []
        n_lines = rng.randint(3, 6) if self.key == "catering" else rng.choice((1, 1, 1, 2, 2, 3))
        chosen = set()
        heads = rng.randint(20, 150)
        for _ in range(n_lines):
            prod = rng.choices(self.products, self.weights)[0]
            if prod["id"] in chosen:
                continue
            chosen.add(prod["id"])
            qty = self._quantity(prod, customer, heads)
            if prod["stocked"]:
                have = self.stock[(prod["id"], branch)]
                qty = min(qty, have)
                if qty <= 0:
                    continue
            lines.append({"product": prod, "qty": qty})
        if not lines:
            return
        self.sale_seq += 1
        sale_id = self.ids("sales")
        occurred = _ts(day, rng, 8, 18)
        total = 0
        for ln in lines:
            line_total = ln["qty"] * ln["product"]["unit_price_cents"]
            total += line_total
            self.t["sale_lines"].append({
                "id": self.ids("sale_lines"), "sale_id": sale_id,
                "product_id": ln["product"]["id"], "quantity": ln["qty"],
                "unit_price_cents": ln["product"]["unit_price_cents"],
                "line_total_cents": line_total,
            })
            if ln["product"]["stocked"]:
                self.stock[(ln["product"]["id"], branch)] -= ln["qty"]
                self._movement(ln["product"], branch, "sale", -ln["qty"], day,
                               f"S-{self.sale_seq:06d}", occurred)
        on_account = customer is not None and self.cust_state[customer["id"]]["b2b"] \
            and p.payment_terms_days > 0
        if self.key == "catering" and customer is not None:
            on_account = True
        method = "account" if on_account else rng.choice(("card", "card", "cash", "eft"))
        self.t["sales"].append({
            "id": sale_id, "business_id": self.business_id,
            "customer_id": customer["id"] if customer else None,
            "number": f"S-{self.sale_seq:06d}", "branch": branch, "occurred_at": occurred,
            "total_cents": total, "vat_cents": _vat(total), "payment_method": method,
            "payment_status": "invoiced" if on_account else "paid",
            "staff_id": rng.choice(self.staff_ids[1:]),
        })
        if on_account:
            self._invoice(sale_id, customer, day, total)
        elif rng.random() < 0.03 and p.returns_window_days > 0:
            self._return(lines, branch, day)

    def _quantity(self, prod: dict, customer: dict | None, heads: int) -> int:
        rng = self.rng
        cat = prod["category"]
        if self.key == "catering":
            if cat in ("Mains", "Sides", "Desserts"):
                return heads
            if cat == "Consumables":
                return heads
            if cat == "Hire":
                return rng.randint(2, 10)
            if cat == "Service":
                return rng.randint(4, 20)
            return rng.randint(1, 4)
        big = customer is not None and self.cust_state[customer["id"]]["b2b"]
        if cat in ("Fasteners", "Timber", "Building"):
            return rng.randint(5, 30) if big else rng.randint(1, 6)
        return rng.randint(1, 4) if big else rng.choice((1, 1, 1, 2))

    def _return(self, lines: list[dict], branch: str, day: date) -> None:
        ln = self.rng.choice(lines)
        if not ln["product"]["stocked"]:
            return
        back = day + timedelta(days=self.rng.randint(1, self.p.returns_window_days))
        if back > self.opts.as_of:
            return
        self.stock[(ln["product"]["id"], branch)] += 1
        self._movement(ln["product"], branch, "return", 1, back, f"R-{self.sale_seq:06d}")

    def _invoice(self, sale_id: int, customer: dict, day: date, total: int) -> None:
        rng, p = self.rng, self.p
        year = day.year
        self.invoice_seq[year] = self.invoice_seq.get(year, 0) + 1
        terms = p.payment_terms_days
        due = day + timedelta(days=terms)
        inv_id = self.ids("invoices")
        state = self.cust_state[customer["id"]]
        paid = 0
        recent = (self.opts.as_of - day).days <= 120
        defaults = (state["bad_payer"] and recent) or rng.random() < 0.004
        if not defaults:
            mean = terms * (1.7 - state["reliability"])
            delay = max(1, int(rng.gauss(mean, max(2.0, terms * 0.35))))
            pay_day = day + timedelta(days=delay)
            if pay_day <= self.opts.as_of:
                if rng.random() < 0.06:
                    part = (total // 2) // 100 * 100
                    self._payment(inv_id, pay_day, part)
                    paid = part
                    if rng.random() < 0.7:
                        rest_day = pay_day + timedelta(days=rng.randint(7, 40))
                        if rest_day <= self.opts.as_of:
                            self._payment(inv_id, rest_day, total - part)
                            paid = total
                else:
                    self._payment(inv_id, pay_day, total)
                    paid = total
        status = "paid" if paid >= total else ("overdue" if due < self.opts.as_of else "open")
        if 0 < paid < total:
            status = "part_paid" if due >= self.opts.as_of else "overdue"
        self.t["invoices"].append({
            "id": inv_id, "business_id": self.business_id, "customer_id": customer["id"],
            "sale_id": sale_id, "number": f"INV-{year}-{self.invoice_seq[year]:04d}",
            "issued_on": day.isoformat(), "due_on": due.isoformat(),
            "total_cents": total, "vat_cents": _vat(total), "paid_cents": paid,
            "status": status,
        })

    def _payment(self, invoice_id: int, day: date, amount: int) -> None:
        self.t["payments"].append({
            "id": self.ids("payments"), "invoice_id": invoice_id,
            "paid_on": day.isoformat(), "amount_cents": amount,
            "method": self.rng.choice(("eft", "eft", "eft", "card")),
        })

    def _replenish(self, day: date) -> None:
        for prod in self.products:
            if not prod["stocked"] or prod["supplier_id"] is None:
                continue
            stop = self.stop_replenish.get(prod["sku"])
            if stop is not None and day >= stop:
                continue
            for branch in self.p.branches:
                key = (prod["id"], branch)
                if self.stock[key] <= prod["reorder_level"] and key not in self.pending:
                    self.pending[key] = day + timedelta(days=self.lead_time[prod["supplier_id"]])

    def _deliveries(self, day: date) -> None:
        for key, arrive in list(self.pending.items()):
            if arrive != day:
                continue
            prod = next(x for x in self.products if x["id"] == key[0])
            qty = prod["reorder_level"] * 4 - self.stock[key]
            ref = f"DN-{self.ids('delivery_notes'):05d}"
            self.stock[key] += qty
            self._movement(prod, key[1], "delivery", qty, day, ref)
            self.t["delivery_notes"].append({
                "id": int(ref[3:]), "business_id": self.business_id, "number": ref,
                "supplier_id": prod["supplier_id"], "product_id": prod["id"],
                "quantity": qty, "recorded_branch": key[1], "signed_branch": key[1],
                "received_on": day.isoformat(),
            })
            del self.pending[key]

    def _transfer(self, day: date) -> None:
        stocked = [x for x in self.products if x["stocked"]]
        prod = self.rng.choice(stocked)
        src, dst = "Main", "Pinetown"
        qty = min(self.stock[(prod["id"], src)] // 4, self.rng.randint(2, 10))
        if qty <= 0:
            return
        ref = f"TR-{self.ids('transfers'):05d}"
        self.stock[(prod["id"], src)] -= qty
        self.stock[(prod["id"], dst)] += qty
        self._movement(prod, src, "transfer_out", -qty, day, ref)
        self._movement(prod, dst, "transfer_in", qty, day, ref)

    def _adjustment(self, day: date) -> None:
        stocked = [x for x in self.products if x["stocked"]]
        if not stocked:
            return
        prod = self.rng.choice(stocked)
        branch = self.rng.choice(self.p.branches)
        qty = min(self.rng.randint(1, 3), self.stock[(prod["id"], branch)])
        if qty <= 0:
            return
        self.stock[(prod["id"], branch)] -= qty
        note = self.rng.choice(("damaged in store", "damaged on delivery", "expired",
                                "count correction"))
        self._movement(prod, branch, "damage" if "damaged" in note else "adjustment",
                       -qty, day, f"ADJ-{day:%Y%m%d}", note=note)

    def _movement(self, prod: dict, branch: str, kind: str, qty: int, day: date,
                  ref: str, occurred: str | None = None, note: str = "") -> None:
        self.t["stock_movements"].append({
            "id": self.ids("stock_movements"), "business_id": self.business_id,
            "product_id": prod["id"], "branch": branch, "kind": kind, "quantity": qty,
            "occurred_at": occurred or f"{day.isoformat()}T07:30:00", "reference": ref,
            "note": note,
        })

    def _monthly_expenses(self, day: date) -> None:
        rng = self.rng
        for cat, lo, hi in self.p.expense_categories:
            if lo == hi:
                self._expense(day, cat, lo, f"{cat} {day:%B %Y}")
                continue
            for _ in range(rng.randint(1, 3)):
                when = day + timedelta(days=rng.randint(0, 27))
                if when > self.opts.as_of:
                    continue
                amount = rng.randint(lo, hi) // 3 // 100 * 100
                self._expense(when, cat, amount, f"{cat} {when:%d %b}")

    def _expense(self, day: date, category: str, amount: int, desc: str,
                 supplier_id: int | None = None, staff_id: int | None = None) -> int:
        eid = self.ids("expenses")
        self.t["expenses"].append({
            "id": eid, "business_id": self.business_id, "occurred_on": day.isoformat(),
            "category": category, "description": desc, "amount_cents": amount,
            "supplier_id": supplier_id,
            "submitted_by": staff_id or self.rng.choice(self.staff_ids[:3]),
        })
        return eid

    # scenarios -----------------------------------------------------------

    def _product(self, sku: str) -> dict:
        for prod in self.products:
            if prod["sku"] == sku:
                return prod
        raise ValueError(f"scenario names unknown SKU {sku} for {self.key}")

    def _apply_stock_scenarios(self) -> None:
        self.count_offsets: dict[tuple[int, str], int] = {}
        for s in self.scen:
            if s["type"] == "misrouted_delivery":
                prod = self._product(s["sku"])
                day = date.fromisoformat(s["date"])
                qty = s["quantity"]
                ref = f"DN-{self.ids('delivery_notes'):05d}"
                self.stock[(prod["id"], s["recorded_branch"])] += qty
                self._movement(prod, s["recorded_branch"], "delivery", qty, day, ref)
                self.t["delivery_notes"].append({
                    "id": int(ref[3:]), "business_id": self.business_id, "number": ref,
                    "supplier_id": prod["supplier_id"], "product_id": prod["id"],
                    "quantity": qty, "recorded_branch": s["recorded_branch"],
                    "signed_branch": s["actual_branch"], "received_on": day.isoformat(),
                })
                key_r = (prod["id"], s["recorded_branch"])
                key_a = (prod["id"], s["actual_branch"])
                self.count_offsets[key_r] = self.count_offsets.get(key_r, 0) - qty
                self.count_offsets[key_a] = self.count_offsets.get(key_a, 0) + qty
                self.answers.append({**s, "delivery_note": ref, "product_id": prod["id"]})
            elif s["type"] == "shrinkage":
                prod = self._product(s["sku"])
                key = (prod["id"], s["branch"])
                if self.stock[key] + self.count_offsets.get(key, 0) < s["quantity"]:
                    raise ValueError(f"shrinkage of {s['quantity']} for {s['sku']} at "
                                     f"{s['branch']} exceeds the stock on hand; pick a "
                                     f"smaller quantity or another SKU")
                self.count_offsets[key] = self.count_offsets.get(key, 0) - s["quantity"]
                self.answers.append({**s, "product_id": prod["id"]})

    def _stock_counts(self) -> None:
        for prod in self.products:
            if not prod["stocked"]:
                continue
            for branch in self.p.branches:
                key = (prod["id"], branch)
                self.t["stock_counts"].append({
                    "id": self.ids("stock_counts"), "business_id": self.business_id,
                    "product_id": prod["id"], "branch": branch,
                    "counted_on": self.opts.as_of.isoformat(),
                    "system_quantity": self.stock[key],
                    "counted_quantity": max(0, self.stock[key] + self.count_offsets.get(key, 0)),
                })

    def _duplicate_expense(self, s: dict) -> None:
        mine = [e for e in self.t["expenses"] if e["business_id"] == self.business_id
                and e["category"] == s["category"]]
        orig = mine[len(mine) // 2]
        dup = self._expense(date.fromisoformat(orig["occurred_on"]), orig["category"],
                            orig["amount_cents"], orig["description"], orig["supplier_id"],
                            orig["submitted_by"])
        self.answers.append({"business": self.key, "type": "duplicate_expense",
                             "expense_ids": [orig["id"], dup]})

    def _outlier_expense(self, s: dict) -> None:
        lo, hi = next((lo, hi) for c, lo, hi in self.p.expense_categories
                      if c == s["category"])
        day = date.fromisoformat(s["date"])
        eid = self._expense(day, s["category"], int(hi * s.get("multiplier", 6)) // 100 * 100,
                            s.get("description", f"{s['category']} {day:%d %b}"))
        self.answers.append({"business": self.key, "type": "outlier_expense",
                             "expense_id": eid, "category": s["category"]})

    def _overdue_answers(self) -> None:
        p = self.p
        if p.late_fee_days <= 0:
            return
        late = []
        for inv in self.t["invoices"]:
            if inv["business_id"] != self.business_id or inv["status"] != "overdue":
                continue
            days = (self.opts.as_of - date.fromisoformat(inv["due_on"])).days
            outstanding = inv["total_cents"] - inv["paid_cents"]
            if days > p.late_fee_days and outstanding > p.late_fee_min_cents:
                late.append(inv["number"])
        self.answers.append({"business": self.key, "type": "late_fee_invoices",
                             "rule": f"more than {p.late_fee_days} days overdue and over "
                                     f"R{p.late_fee_min_cents // 100:,} outstanding",
                             "invoices": late})


def _segment(key: str, b2b: bool, rng: random.Random) -> str:
    if key == "hardware":
        return "Contractor" if b2b else "Retail"
    if key == "catering":
        return rng.choice(("Corporate", "School")) if b2b else "Private event"
    return rng.choice(("Walk-in", "Online"))


def _months_before(d: date, months: int) -> date:
    y, m = d.year, d.month - months
    while m <= 0:
        m += 12
        y -= 1
    return date(y, m, 1)


def _poisson(rng: random.Random, lam: float) -> int:
    if lam <= 0:
        return 0
    limit, k, prod = math.exp(-lam), 0, rng.random()
    while prod > limit:
        k += 1
        prod *= rng.random()
    return k


def _slug(text: str) -> str:
    return "-".join("".join(ch.lower() if ch.isalnum() else " " for ch in text).split())


TABLES = ("businesses", "staff", "suppliers", "products", "customers", "sales",
          "sale_lines", "invoices", "payments", "stock_movements", "delivery_notes",
          "stock_counts", "expenses")


def generate(opts: Options | None = None) -> tuple[dict[str, list[dict]], list[dict]]:
    """Return (tables, answers). Answers describe every planted problem."""
    opts = opts or Options()
    tables: dict[str, list[dict]] = {name: [] for name in TABLES}
    answers: list[dict] = []
    scenarios = load_scenarios(opts.scenario_file)
    ids = _Ids()
    for key in opts.businesses:
        if key not in PROFILES:
            raise ValueError(f"unknown business {key!r}; choose from {sorted(PROFILES)}")
        _BusinessSim(key, PROFILES[key], opts, ids, tables, scenarios, answers).run()
    for name in ("sales", "invoices", "payments", "stock_movements", "expenses"):
        tables[name].sort(key=lambda r: (r.get("occurred_at") or r.get("issued_on")
                                         or r.get("paid_on") or r.get("occurred_on"), r["id"]))
    tables["delivery_notes"].sort(key=lambda r: r["id"])
    return tables, answers
