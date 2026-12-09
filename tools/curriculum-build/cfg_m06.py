# ---------------- Module 06
JUNK.update([9625, 9626, 9731, 12091, 11413, 12045, 12049, 12053])
T(9733, 3, end=9857)
for _t, _c in [(9631, 2), (10183, 2), (10662, 4), (11080, 2), (11351, 2), (11423, 2), (11462, 2), (11757, 2), (11843, 3), (11894, 2)]:
    T(_t, _c)
T(11692, 2, header=['Assessment area', 'Marks'])
R(11514, 11542, '''#### Database relationship architecture

| Entity | Role |
|---|---|
| Businesses | One business can have multiple members, customers and products. |
| Users | Account identities |
| Business members | Business access and roles |
| Customers | Customer records |
| Products | Products and categories |
| Transactions | Business sales and transaction records |
| Transaction items | Products sold |
| Inventory movements | Stock changes |
| Audit logs | Important business activity |''')
for _n in [11545, 11555, 11563, 11569, 11575]:
    R(_n, _n, '##### ' + L(_n).strip())
R(9907, 9915, '''**Temporary memory versus persistent storage**

| Application memory | Database |
|---|---|
| Temporary data | Persistent data |
| Lost when process ends | Stored beyond process lifetime |''')
R(9979, 10000, '''#### Visual example

**Customers table**

| id | name | email |
|---|---|---|
| 1 | Sarah | sarah@example.com |
| 2 | David | david@example.com |

**Transactions table**

| id | customer_id | amount |
|---|---|---|
| 101 | 1 | R500 |
| 102 | 2 | R250 |''')
R(10523, 10523, '**INNER JOIN**'); R(10527, 10527, '**LEFT JOIN**')
M06_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Curriculum specification · Intermediate · 4 weeks · 20 lessons*"""
doc('06-module-06-databases-and-data-engineering.md', 'Module 06: Databases and Data Engineering Foundations',
    [M06_HEAD, (9630, 12131)], lang='sql')
