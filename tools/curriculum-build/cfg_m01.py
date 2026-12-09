# ---------------- Module 01
JUNK.update([16201, 16517, 16543, 16544, 16757])
R(16203, 16210, '''1. Install Python 3 from the official Python website.
2. Install Visual Studio Code.
3. Install the Python extension.
4. Create a folder named `software-engineering`.
5. Create a file named `hello.py`.
6. Enter:

   ```python
   print("Hello, Software Engineering!")
   ```

7. Run the file using the editor or terminal.''')
R(16212, 16213, '''#### Expected output

```text
Hello, Software Engineering!
```''')
R(16252, 16252, '''```python
# My first Python programme
print("Welcome to my application")
print("I am learning Python")
print("I am becoming a software engineer")
```''')
R(16301, 16301, '''```python
customer_name = "Ashley"
customer_age = 26
account_balance = 1250.75
is_customer_active = True

print(customer_name)
print(customer_age)
print(account_balance)
print(is_customer_active)
```''')
R(16349, 16349, '''```python
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Product:", product_name)
print("Total:", total)
```''')
R(16398, 16398, '''```python
order_total = float(input("Enter order total: "))

if order_total >= 500:
    print("You qualify for free delivery.")
elif order_total >= 250:
    print("You qualify for discounted delivery.")
else:
    print("Standard delivery fees apply.")
```''')
R(16450, 16450, '''```python
price = 100
quantity = "3"

total = price * quantity

print("Total:", total)
```''')
R(16456, 16457, '''Expected correction:

```python
price = 100
quantity = int("3")

total = price * quantity

print("Total:", total)
```''')
R(16489, 16489, '''```python
print("PERSONAL FINANCE CALCULATOR")

name = input("Enter your name: ")
income = float(input("Enter monthly income: "))

rent = float(input("Enter monthly rent: "))
food = float(input("Enter food expenses: "))
transport = float(input("Enter transport expenses: "))

total_expenses = rent + food + transport
remaining_balance = income - total_expenses

if income > 0:
    spending_percentage = (total_expenses / income) * 100
else:
    spending_percentage = 0

print("\\nFINANCIAL SUMMARY")
print("Name:", name)
print("Monthly income:", income)
print("Total expenses:", total_expenses)
print("Remaining balance:", remaining_balance)
print("Income spent:", spending_percentage, "%")

if remaining_balance > 0:
    print("You have money remaining.")
elif remaining_balance == 0:
    print("Your income and expenses are equal.")
else:
    print("Your expenses exceed your income.")
```''')
R(16538, 16538, '''```python
income = 15000
rent = 5000
food = 2500
transport = 1500

total_expenses = rent + food + transport
balance = income - total_expenses

assert total_expenses == 9000
assert balance == 6000
```''')
R(16556, 16557, 'The tutor must not:')
R(16564, 16586, '''> **Student:** I don't understand what a variable is.
>
> **AI tutor:** Think of a variable as a labelled container that stores information.
>
> For example:
>
> ```python
> customer_name = "Ashley"
> ```
>
> Here:
>
> - `customer_name` is the label.
> - `"Ashley"` is the information stored in the variable.
> - The equals sign assigns the information to the variable.
>
> You can use that variable later:
>
> ```python
> print(customer_name)
> ```
>
> The programme displays:
>
> ```text
> Ashley
> ```
>
> Let's check your understanding. If we write:
>
> ```python
> product_price = 150
> ```
>
> What information is stored in `product_price`?''')
T(16628, 3, end=16647, header=['Level', 'Indicative progress', 'Meaning'])
R(16733, 16733, '`DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED`')

M01_HEAD = '''*Software Engineering Academy · Programme A: Software Engineering*
*Instructional design pack · Beginner · 4-5 weeks · 12 lessons*

> **Source status.** The start of this pack (original sections 1-4 and the detailed design of Lessons 01-04) was not in the pasted material: the paste began part-way through the conversation. Sections 1-4 below are rebuilt from the Academy Curriculum Blueprint and the Module 01 competency map. Lessons 01-04 are outline only and still need full narration scripts, exercises and knowledge checks. Section 5 onward is the original detailed pack.

## 1. Module overview

| Attribute | Specification |
|---|---|
| Level | Beginner |
| Estimated duration | 4-5 weeks |
| Lessons | 12 |
| Primary language | Python |
| Prerequisites | None |
| Module project | Personal Finance Calculator (command line) |

**Objective:** Teach students how computers work and introduce programming through Python.

**Module assessment:** A command-line personal finance calculator that accepts income and expenses and calculates remaining money.

**Competency gate:** Students must demonstrate that they can write simple programs without copying solutions.

## 2. The 12-lesson curriculum

This list follows the detailed pack and the lesson directory structure in section 9. It replaces the earlier blueprint list, which had separate lessons for "User input and output" and "Practical problem solving". Those topics are now covered in Lessons 09 and 11.

| # | Lesson | Focus | Competency |
|---|---|---|---|
| 01 | Introduction to Computing | Hardware, software, operating systems and applications | `COMPUTING_FOUNDATIONS_01` |
| 02 | How the Internet and the Web Work | Servers, clients, browsers, DNS and HTTP | `COMPUTING_FOUNDATIONS_02` |
| 03 | Introduction to Programming | What programming languages are and how programs execute | `COMPUTING_FOUNDATIONS_03` |
| 04 | Computational Thinking | Breaking problems into smaller steps | `PROBLEM_SOLVING_01` |
| 05 | Algorithms and Pseudocode | Sequence, selection, repetition and pseudocode | `PROBLEM_SOLVING_02` |
| 06 | Your Development Environment | Installing Python, VS Code and running programs | `DEVELOPMENT_ENVIRONMENT_01` |
| 07 | Your First Python Program | `print()`, comments and sequential execution | `PYTHON_FUNDAMENTALS_01` |
| 08 | Variables and Data Types | Strings, integers, floats, booleans and type conversion | `PYTHON_FUNDAMENTALS_02` |
| 09 | Operators and User Input | Arithmetic, comparison and logical operators; `input()` | `PYTHON_FUNDAMENTALS_03` |
| 10 | Making Decisions with Python | `if`, `elif`, `else` and indentation | `PYTHON_FUNDAMENTALS_04` |
| 11 | Problem Solving and Debugging | Syntax, runtime and logical errors | `DEBUGGING_FOUNDATIONS_01` |
| 12 | Module Project: Personal Finance Calculator | Combining all Module 01 fundamentals | `MODULE_01_PROJECT` |

## 3. Lessons 01-04: outline only

The detailed design for these lessons is missing. Each still needs learning objectives, a narration script, visual direction, a demonstration, a knowledge check and a practical exercise, in the same format as Lessons 05-11.

### Lesson 01: Introduction to Computing

- **Must learn:** hardware, software, operating systems and applications.
- **Competency:** `COMPUTING_FOUNDATIONS_01`: distinguish hardware and software.

### Lesson 02: How the Internet and the Web Work

- **Must learn:** servers, clients, browsers, DNS and HTTP.
- **Competency:** `COMPUTING_FOUNDATIONS_02`: explain client-server communication.

### Lesson 03: Introduction to Programming

- **Must learn:** what programming languages are and how programs execute.
- **Competency:** `COMPUTING_FOUNDATIONS_03`: explain programming concepts.

### Lesson 04: Computational Thinking

- **Must learn:** breaking problems into smaller steps.
- **Competency:** `PROBLEM_SOLVING_01`: break problems into smaller tasks.

## 4. Practical exercises across the module

- Build a basic calculator.
- Create a simple age calculator.
- Develop a programme that determines whether a number is even or odd.
- Build a basic shopping total calculator.
- Create a simple password validation exercise.

## 5. Detailed instructional design: Lessons 05-12'''

R(16351, 16355, '''| Category | Operators |
|---|---|
| Arithmetic | `+` `-` `*` `/` `//` `%` `**` |
| Comparison | `==` `!=` `>` `<` `>=` `<=` |
| Logical | `and` `or` `not` |
| Assignment | `=` `+=` `-=` `*=` |''')
R(16648, 16648, '''These percentages are illustrative progress indicators, not evidence by themselves. The system should use assessment results, exercise performance and explanations to determine competency.

> **Reconciliation note.** Modules 02-08 and the capstone record each assessment decision with three states: *Not demonstrated*, *Developing* and *Competent*. Use this five-level scale only as the student-facing progress display. Suggested mapping: Not introduced and Learning = Not demonstrated; Practising = Developing; Demonstrated and Mastered = Competent. Confirm this mapping before building the competency engine.''')
doc('01-module-01-computing-and-programming-foundations.md', 'Module 01: Computing and Programming Foundations',
    [M01_HEAD, (16092, 16756, {'next_sec': 6})], lang='python')
