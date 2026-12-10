"""Policy and procedure documents for each fictional business.

Each document has front matter (id, title, access level, owner, updated date)
so the knowledge-system projects can test parsing, metadata and access control.
Access levels: all_staff, managers, payroll.
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass

from .profiles import PROFILES, BusinessProfile


@dataclass(frozen=True)
class Document:
    doc_id: str
    business: str
    title: str
    access_level: str
    owner: str
    updated_on: str
    body: str

    def markdown(self) -> str:
        front = (f"---\nid: {self.doc_id}\nbusiness: {self.business}\ntitle: {self.title}\n"
                 f"access_level: {self.access_level}\nowner: {self.owner}\n"
                 f"updated_on: {self.updated_on}\n---\n\n")
        return front + f"# {self.title}\n\n" + self.body.strip() + "\n"

    def html(self) -> str:
        meta = "".join(
            f'<meta name="{k}" content="{html.escape(v)}">'
            for k, v in (("doc-id", self.doc_id), ("business", self.business),
                         ("access-level", self.access_level), ("owner", self.owner),
                         ("updated-on", self.updated_on)))
        return (f"<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">{meta}"
                f"<title>{html.escape(self.title)}</title></head><body>\n"
                f"<h1>{html.escape(self.title)}</h1>\n{_md_to_html(self.body)}</body></html>\n")


def _rand(cents: int) -> str:
    rands = cents / 100
    return f"R{rands:,.0f}".replace(",", " ") if rands == int(rands) else f"R{rands:,.2f}"


def _common(p: BusinessProfile) -> list[tuple[str, str, str, str, str]]:
    """(slug, title, access, owner, body) shared by every business."""
    leave = f"""
## Annual leave

Full-time staff earn 15 working days of annual leave per year, accrued monthly.

## Carry-over

Up to 5 days of unused annual leave may be carried over to the next leave year. Carried-over days must be taken by 31 March, after which they lapse. Requests to carry over more than 5 days need written approval from the owner.

## Sick leave

Staff are entitled to 30 days of paid sick leave in each three-year cycle. A medical certificate is required for absences of more than two consecutive days.

## Family responsibility leave

Staff may take 3 days of family responsibility leave per year, as provided for in the Basic Conditions of Employment Act.

## How to apply

Apply for leave through the platform at least 10 working days in advance, except for sick leave. The manager approves or declines within 3 working days.
"""
    payroll = f"""
## Pay dates

Salaries are paid on the 25th of each month. If the 25th falls on a weekend or public holiday, salaries are paid on the last working day before it.

## Salary bands

| Band | Roles | Monthly range |
|---|---|---|
| A | Sales assistant, driver, kitchen assistant | R7 500 to R11 000 |
| B | Senior assistant, bookkeeper | R11 000 to R18 000 |
| C | Manager | R18 000 to R32 000 |

## Overtime

Overtime must be approved in advance by the manager and is paid at one and a half times the normal hourly rate.

## Confidentiality

Payroll information is confidential. Only the owner and the bookkeeper may view individual salaries.
"""
    refunds = f"""
## Refunds over the limit

Staff may process refunds up to {_rand(200_000)} on their own. Refunds over {_rand(200_000)} need a manager's approval in the platform before the money is returned.

## Steps

1. Find the original sale by its number or the customer's details.
2. Check the returns policy conditions and the condition of the goods.
3. For refunds over {_rand(200_000)}, request manager approval and wait for it.
4. Refund to the original payment method. Cash refunds are only given for cash sales.
5. Record the reason for the refund in the sale's notes.

## Cash-up discrepancies

If the cash-up at closing differs from the expected amount by more than {_rand(5_000)}, the manager must record the discrepancy and the explanation the same day.
"""
    return [
        ("leave-policy", "Staff Leave Policy", "all_staff", "Owner", leave),
        ("payroll-policy", "Payroll Policy", "payroll", "Bookkeeper", payroll),
        ("refund-procedure", "Refund and Cash-up Procedure for Managers", "managers",
         "Manager", refunds),
    ]


def _specific(key: str, p: BusinessProfile) -> list[tuple[str, str, str, str, str]]:
    docs = []
    if p.returns_window_days > 0:
        electrical = ("\n## Electrical goods\n\nElectrical goods and power tools may be returned "
                      "within 7 days if unused and in their original packaging. Faulty items are "
                      "handled under the supplier's warranty after 7 days.\n"
                      if key == "hardware" else "")
        docs.append(("returns-policy", "Returns Policy", "all_staff", "Manager", f"""
## Returns window

Customers may return items within {p.returns_window_days} days of purchase with proof of purchase. Items must be unused and in a condition to be sold again.
{electrical}
## Items we cannot accept

Items cut or mixed to order, such as tinted paint or timber cut to length, cannot be returned unless faulty.

## Refund method

Refunds are made to the original payment method. Store credit may be offered instead if the customer agrees.
"""))
    if p.payment_terms_days > 0:
        docs.append(("payment-terms", "Account Payment Terms and Late Fees", "all_staff",
                     "Bookkeeper", f"""
## Terms

Account customers must pay invoices within {p.payment_terms_days} days of the invoice date.

## Reminders

A first reminder is sent 3 days after the due date. A second reminder is sent 14 days after the due date. Reminders must be polite and must state the invoice number, the amount outstanding and how to pay.

## Late fees

A late fee of 2% of the outstanding amount per month applies to invoices more than {p.late_fee_days} days overdue with more than {_rand(p.late_fee_min_cents)} outstanding. Late fees are never applied without the owner's approval.

## Account holds

Accounts with any invoice more than 90 days overdue are placed on hold. New sales to that customer must be paid in advance until the account is settled.
"""))
    if key == "hardware":
        docs.append(("supplier-agreement-swift-couriers", "Supplier Agreement: Swift Couriers",
                     "managers", "Owner", """
## Parties

This agreement is between Mthembu Hardware and Swift Couriers for the delivery of goods to customers.

## Delivery Charges

### Durban Region

The fee is R80 per delivery within the Durban metro area, for parcels up to 30kg.

### Outside Durban

Deliveries outside the Durban metro area are charged at R6.50 per kilometre, with a minimum of R180.

## Late Deliveries

Swift Couriers must deliver within 2 working days of collection. For each delivery that arrives more than 1 working day late, Mthembu Hardware may deduct 50% of that delivery's fee from the next invoice.

## Term

This agreement runs for 12 months from 1 April 2025 and renews automatically unless either party gives 30 days' written notice.
"""))
        docs.append(("stock-procedure", "Stock Receiving and Transfer Procedure", "all_staff",
                     "Manager", """
## Receiving deliveries

Every delivery must be checked against the supplier's delivery note before it is accepted. The person receiving the goods signs the delivery note at the branch where the goods are physically received and records the delivery in the platform at that same branch.

## Transfers between branches

Stock moved between Main and Pinetown must be recorded as a transfer in the platform on the day it is moved, with the transfer number written on the goods.

## Stock counts

A full stock count is done at the end of each quarter. Differences of more than 5% for any item must be investigated before the count is closed.
"""))
    if key == "catering":
        docs.append(("event-booking-policy", "Event Booking and Cancellation Policy", "all_staff",
                     "Owner", """
## Deposits

A 50% deposit confirms a booking. The balance is invoiced after the event and is payable within 14 days.

## Final numbers

Final guest numbers are required 5 working days before the event. We charge for the final number given or the number served, whichever is higher.

## Cancellations

Cancellations more than 14 days before the event receive a full refund of the deposit. Cancellations between 7 and 14 days receive a 50% refund. Cancellations within 7 days are not refunded.

## Dietary requirements

Halaal, vegetarian and gluten-free meals are available with 5 working days' notice.
"""))
        docs.append(("food-safety", "Food Safety Procedure", "all_staff", "Manager", """
## Temperatures

Hot food must be held at or above 63 degrees Celsius. Cold food must be held at or below 5 degrees Celsius. Record holding temperatures every 2 hours during an event.

## Leftovers

Food that has been served at an event may not be reused or sold.
"""))
    if key == "clothing":
        docs.append(("online-orders", "Online Orders and Delivery", "all_staff", "Manager", """
## Delivery

Online orders are delivered by Swift Couriers. Delivery within Cape Town costs R65 and takes 1 to 2 working days. Orders over R1 000 are delivered free.

## Online returns

Online orders may be returned within 14 days of delivery. The customer pays the return courier fee unless the item is faulty or we sent the wrong item.

## Sizing

Each product page shows a size guide. Exchanges for a different size are free within 14 days.
"""))
    return docs


def build_documents(businesses: tuple[str, ...] = ("hardware", "catering", "clothing"),
                    updated_on: str = "2026-03-01") -> list[Document]:
    out: list[Document] = []
    for key in businesses:
        p = PROFILES[key]
        for slug, title, access, owner, body in _common(p) + _specific(key, p):
            out.append(Document(f"{p.slug}/{slug}", key, title, access, owner, updated_on, body))
    return out


def _md_to_html(md: str) -> str:
    """Tiny Markdown subset: headings, paragraphs, ordered lists and tables."""
    lines, out, i = md.strip().splitlines(), [], 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
            continue
        m = re.match(r"^(#{2,4}) (.*)", line)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{html.escape(m.group(2))}</h{level}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                if not all(set(c) <= {"-"} for c in cells):
                    rows.append(cells)
                i += 1
            head, *body = rows
            out.append("<table><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in head)
                       + "</tr>" + "".join("<tr>" + "".join(
                           f"<td>{html.escape(c)}</td>" for c in r) + "</tr>" for r in body)
                       + "</table>")
        elif re.match(r"^\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append(re.sub(r"^\d+\. ", "", lines[i]))
                i += 1
            out.append("<ol>" + "".join(f"<li>{html.escape(t)}</li>" for t in items) + "</ol>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||\d+\. )", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{html.escape(' '.join(para))}</p>")
    return "\n".join(out) + "\n"
