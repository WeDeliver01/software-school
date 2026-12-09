# ---------------- Module 04
JUNK.update([4409, 4410, 4489, 6183, 6727, 6764, 6765])
T(4415, 2, end=4445)
T(4491, 3, end=4615)
R(4636 - 0, 4636, '### Lesson 01: Introduction to Modern Frontend Engineering') if False else None
R(5460, 5470, '''| Option | Setting |
|---|---|
| TypeScript | Yes |
| ESLint | Yes |
| Tailwind CSS | Optional, but recommended for this course |
| App Router | Yes |
| Source directory | Yes |
| Import alias | `@/*` |''')
R(6157, 6186, '''#### Required application sections

| # | Section | Contents |
|---|---|---|
| 1 | Dashboard | Financial summaries, revenue chart, recent activity and business metrics. |
| 2 | Customer management | Customer listing, search, filters, details and customer registration. |
| 3 | Products and inventory | Product records, stock quantities, categories and inventory status. |
| 4 | Sales and transactions | Transaction history, status labels, search and filtering. |
| 5 | Reports | Revenue trends, expense summaries and transaction reporting. |
| 6 | Authentication interface | Sign-in, logout, user profile and role-based navigation presentation. |''')
T(6308, 2, header=['Assessment area', 'Marks'])
T(6371, 2)
T(6460, 3)
T(6513, 2)
R(4683, 4701, '''**From individual pages to application architecture**

| Traditional approach | Component approach |
|---|---|
| HTML page | Application |
| Separate CSS | Header, Sidebar, Cards, Tables |
| Separate JS | Reusable components |
| Repeated structures | |''')
R(5518, 5544, '''#### Example structure

```text
src/
  app/
    layout.tsx
    page.tsx
    dashboard/
      page.tsx
    customers/
      page.tsx
      [id]/
        page.tsx
    inventory/
      page.tsx
    reports/
      page.tsx
```

`customers/page.tsx` renders the customer list. `customers/[id]/page.tsx` renders a single customer record.''')
R(5956, 5956, '#### Practical exercise\n\nBuild a dashboard with:')
M04_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 5-6 weeks · 20 lessons*"""
doc('04-module-04-modern-frontend-engineering.md', 'Module 04: Modern Frontend Engineering',
    [M04_HEAD, (4414, 6763)], lang='tsx')
