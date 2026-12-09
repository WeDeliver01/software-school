# ---------------- Module 05
JUNK.update([6768, 6769, 6856, 8907, 9569, 9571])
T(6774, 2, end=6806) if False else None
T(6858, 3, end=6982)
R(8891, 8915, '''#### Required API sections

| # | Section | Responsibilities |
|---|---|---|
| 1 | Customer management | Create, retrieve, update, search and delete customers. |
| 2 | Products and inventory | Manage products, categories, stock quantities and product status. |
| 3 | Transactions | Record transactions, retrieve transaction history and filter records. |
| 4 | Business reporting | Provide revenue summaries, transaction totals and reporting data. |
| 5 | Authentication and permissions | Registration, login, logout, authenticated sessions and role-based permissions. |''')
R(9612, 9620, '''| Layer | Built in |
|---|---|
| Frontend | Module 04 |
| Backend | Module 05 |
| Database | Module 06 |''')
for _t, _c in [(6774, 2), (7263, 3), (7408, 3), (7970, 2), (8100, 4), (8244, 2), (8849, 2), (8920, 3), (9215, 2), (9303, 3), (9354, 2)]:
    T(_t, _c)
T(9154, 2, header=['Assessment area', 'Marks'])
JUNK.update([8839, 9505])
R(7036, 7049, '''**How a web application communicates**

| Layer | Example |
|---|---|
| Frontend | React / Next.js application |
| (HTTP requests and responses) | |
| Backend | Node.js / TypeScript API |
| Database | Persistent records |
| External services | Payments, email, maps |''')
R(8628, 8647, '''Example endpoint:

```http
GET /api/v1/customers
```

Example OpenAPI fragment:

```yaml
openapi: 3.0.3

info:
  title: Business Management API
  version: 1.0.0

paths:
  /api/v1/customers:
    get:
      summary: Retrieve customers
      responses:
        "200":
          description: Customers retrieved
        "401":
          description: Authentication required
```''')
M05_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 5-6 weeks · 20 lessons*"""
doc('05-module-05-backend-engineering-and-apis.md', 'Module 05: Backend Engineering and APIs',
    [M05_HEAD, (6773, 9622)], lang='ts')
