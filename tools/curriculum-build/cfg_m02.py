# ---------------- Module 02
JUNK.update([2201])
T(16, 2, end=31, header=['Attribute', 'Specification'])
T(84, 3, end=183, header=['#', 'Lesson', 'Focus'])
T(1581, 2, end=1619)
JUNK.update([1510])
R(1661, 1661, '**Customer**'); R(1669, 1669, '**Product**'); R(1690, 1690, '**Transaction**')
R(1726, 1757, """```text
BUSINESS MANAGEMENT SYSTEM
MAIN MENU

1. Customer management
2. Product management
3. Inventory management
4. Record a sale
5. Business reports
6. Save application data
0. Exit application

Select an option to continue: _
```""")
T(1762, 2)
T(1811, 3)
T(1895, 2, end=1929)
R(1931, 1950, '''#### Example: debugging a student's code

Student submission:

```python
def calculate_total(price, quantity):
    total = price * quantity


result = calculate_total(100, 3)

print(result)
```

> **AI tutor response:** Your function successfully calculates the total internally, but it does not send the result back to the part of the programme that called it.
>
> Consider the difference between displaying a value and returning a value.
>
> Here is a hint: Python uses a specific keyword to send a result back from a function.
>
> Can you identify which keyword you need?''')
R(1658, 1658, 'This prepares them for the database concepts introduced in Module 06.')
T(1957, 2)
R(2046, 2050, "**Format:** 60 marks, 90 minutes.")
T(2052, 2)
T(2101, 2)
R(2171, 2184, """| | Covered |
|---|---|
| **End of Module 02** | Python, OOP, Git. Students can write structured programmes, manage data, work with files and build a multi-feature application. |
| **Module 03** | HTML, CSS, JavaScript, TypeScript. Students will learn how browsers render websites and how users interact with software through graphical interfaces. |""")

M02_HEAD = """*Software Engineering Academy · Programme A: Software Engineering*
*Instructional design pack · Beginner to intermediate · 5-6 weeks · 20 lessons · Version 1.0*"""
doc('02-module-02-intermediate-programming.md', 'Module 02: Intermediate Programming and Software Logic',
    [M02_HEAD, (9, 2200)], lang='python')
