# Module 01 project: Personal Finance Calculator

Build a command-line program that asks for a name, a monthly income and three monthly expenses, then prints a summary and says whether the balance is positive, zero or negative. The full brief is in Module 01, Lesson 12.

## Get started

1. Install Python 3.10 or later and pytest: `pip install pytest`.
2. Open `finance.py`. It runs, but most of the program is still `TODO` comments.
3. Run the tests: `python -m pytest`. Almost all of them fail at first. Your job is to make them pass without changing the tests.
4. Run your program yourself as well: `python finance.py`.

## The contract the tests rely on

The tests run your program as a real user would, typing one answer per prompt. So the order of the questions matters.

**Prompts, in this order:**

1. Name
2. Monthly income
3. Rent
4. Food
5. Transport

**Validation.** If an answer is not acceptable, print a message that contains the word `invalid` and ask the same question again:

- An empty name (or only spaces).
- An amount that is not a number, such as `three thousand`.
- A negative amount.

Zero is a valid amount, and a zero income must not crash the program.

**Summary lines.** After the answers, print these lines. Upper and lower case do not matter, and you may format numbers with decimals, a currency symbol or spaces:

```text
Total expenses: 9000.00
Remaining balance: 6000.00
Income spent: 60.0%
```

When the income is zero, print `Income spent: 0%`.

**Balance status.** Print exactly one of these sentences:

```text
You have money remaining.
Your income and expenses are equal.
Your expenses exceed your income.
```

## Extra challenges

If you add the extra challenges (more categories, a savings goal, an 80% warning, formatted currency), keep the five prompts above in the same order. Put any extra questions behind a command-line option, for example `python finance.py --extended`, so the automated tests still work.

## How it is assessed

- The public tests in `tests/` check the ten scenarios in the brief.
- Hidden tests use different values, several invalid answers in a row and edge cases. A program that prints fixed answers will fail them.
- An AI-assisted code review checks readability, and you explain your solution in a short written or recorded explanation.

See the rubric and passing requirements in Module 01, section 6.
