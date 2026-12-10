-- Business Management Platform seed schema (PostgreSQL).
-- Money is stored in integer cents (South African rand). Timestamps are local time.

CREATE TABLE businesses (
    id                  integer PRIMARY KEY,
    slug                text NOT NULL UNIQUE,
    name                text NOT NULL,
    kind                text NOT NULL,
    city                text NOT NULL,
    branches            text NOT NULL,
    payment_terms_days  integer NOT NULL,
    vat_number          text NOT NULL,
    created_at          timestamp NOT NULL
);

CREATE TABLE staff (
    id            integer PRIMARY KEY,
    business_id   integer NOT NULL REFERENCES businesses(id),
    name          text NOT NULL,
    email         text NOT NULL UNIQUE,
    role          text NOT NULL,
    access_level  text NOT NULL CHECK (access_level IN ('owner', 'manager', 'payroll', 'staff'))
);

CREATE TABLE suppliers (
    id                  integer PRIMARY KEY,
    business_id         integer NOT NULL REFERENCES businesses(id),
    code                text NOT NULL,
    name                text NOT NULL,
    email               text NOT NULL,
    lead_time_days      integer NOT NULL,
    payment_terms_days  integer NOT NULL,
    UNIQUE (business_id, code)
);

CREATE TABLE products (
    id                integer PRIMARY KEY,
    business_id       integer NOT NULL REFERENCES businesses(id),
    sku               text NOT NULL,
    name              text NOT NULL,
    category          text NOT NULL,
    unit_price_cents  integer NOT NULL CHECK (unit_price_cents >= 0),
    unit_cost_cents   integer NOT NULL CHECK (unit_cost_cents >= 0),
    reorder_level     integer NOT NULL CHECK (reorder_level >= 0),
    supplier_id       integer REFERENCES suppliers(id),
    stocked           boolean NOT NULL,
    active            boolean NOT NULL,
    UNIQUE (business_id, sku)
);

CREATE TABLE customers (
    id            integer PRIMARY KEY,
    business_id   integer NOT NULL REFERENCES businesses(id),
    code          text NOT NULL,
    name          text NOT NULL,
    is_business   boolean NOT NULL,
    email         text NOT NULL,
    phone         text NOT NULL,
    city          text NOT NULL,
    segment       text NOT NULL,
    created_at    timestamp NOT NULL,
    archived      boolean NOT NULL,
    UNIQUE (business_id, code)
);

CREATE TABLE sales (
    id              integer PRIMARY KEY,
    business_id     integer NOT NULL REFERENCES businesses(id),
    customer_id     integer REFERENCES customers(id),
    number          text NOT NULL,
    branch          text NOT NULL,
    occurred_at     timestamp NOT NULL,
    total_cents     integer NOT NULL CHECK (total_cents >= 0),
    vat_cents       integer NOT NULL,
    payment_method  text NOT NULL,
    payment_status  text NOT NULL CHECK (payment_status IN ('paid', 'invoiced')),
    staff_id        integer NOT NULL REFERENCES staff(id),
    UNIQUE (business_id, number)
);

CREATE TABLE sale_lines (
    id                integer PRIMARY KEY,
    sale_id           integer NOT NULL REFERENCES sales(id),
    product_id        integer NOT NULL REFERENCES products(id),
    quantity          integer NOT NULL CHECK (quantity > 0),
    unit_price_cents  integer NOT NULL,
    line_total_cents  integer NOT NULL
);

CREATE TABLE invoices (
    id            integer PRIMARY KEY,
    business_id   integer NOT NULL REFERENCES businesses(id),
    customer_id   integer NOT NULL REFERENCES customers(id),
    sale_id       integer NOT NULL REFERENCES sales(id),
    number        text NOT NULL,
    issued_on     date NOT NULL,
    due_on        date NOT NULL,
    total_cents   integer NOT NULL,
    vat_cents     integer NOT NULL,
    paid_cents    integer NOT NULL,
    status        text NOT NULL CHECK (status IN ('open', 'part_paid', 'paid', 'overdue')),
    UNIQUE (business_id, number)
);

CREATE TABLE payments (
    id            integer PRIMARY KEY,
    invoice_id    integer NOT NULL REFERENCES invoices(id),
    paid_on       date NOT NULL,
    amount_cents  integer NOT NULL CHECK (amount_cents > 0),
    method        text NOT NULL
);

CREATE TABLE stock_movements (
    id           integer PRIMARY KEY,
    business_id  integer NOT NULL REFERENCES businesses(id),
    product_id   integer NOT NULL REFERENCES products(id),
    branch       text NOT NULL,
    kind         text NOT NULL CHECK (kind IN ('opening', 'sale', 'return', 'delivery',
                     'transfer_in', 'transfer_out', 'damage', 'adjustment')),
    quantity     integer NOT NULL,
    occurred_at  timestamp NOT NULL,
    reference    text NOT NULL,
    note         text NOT NULL
);

CREATE TABLE delivery_notes (
    id               integer PRIMARY KEY,
    business_id      integer NOT NULL REFERENCES businesses(id),
    number           text NOT NULL UNIQUE,
    supplier_id      integer REFERENCES suppliers(id),
    product_id       integer NOT NULL REFERENCES products(id),
    quantity         integer NOT NULL,
    recorded_branch  text NOT NULL,
    signed_branch    text NOT NULL,
    received_on      date NOT NULL
);

CREATE TABLE stock_counts (
    id                integer PRIMARY KEY,
    business_id       integer NOT NULL REFERENCES businesses(id),
    product_id        integer NOT NULL REFERENCES products(id),
    branch            text NOT NULL,
    counted_on        date NOT NULL,
    system_quantity   integer NOT NULL,
    counted_quantity  integer NOT NULL
);

CREATE TABLE expenses (
    id            integer PRIMARY KEY,
    business_id   integer NOT NULL REFERENCES businesses(id),
    occurred_on   date NOT NULL,
    category      text NOT NULL,
    description   text NOT NULL,
    amount_cents  integer NOT NULL CHECK (amount_cents > 0),
    supplier_id   integer REFERENCES suppliers(id),
    submitted_by  integer NOT NULL REFERENCES staff(id)
);

CREATE INDEX idx_sales_business_time ON sales (business_id, occurred_at);
CREATE INDEX idx_invoices_business_status ON invoices (business_id, status, due_on);
CREATE INDEX idx_movements_product ON stock_movements (product_id, branch, occurred_at);
CREATE INDEX idx_expenses_business_time ON expenses (business_id, occurred_on);

CREATE TABLE support_messages (
    id            integer PRIMARY KEY,
    business_id   integer NOT NULL REFERENCES businesses(id),
    customer_id   integer REFERENCES customers(id),
    channel       text NOT NULL,
    received_at   timestamp NOT NULL,
    language      text NOT NULL,
    subject       text NOT NULL,
    body          text NOT NULL,
    category      text NOT NULL,
    needs_human   boolean NOT NULL,
    "references"  text NOT NULL
);
