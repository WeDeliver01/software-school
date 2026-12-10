# Module 02 project: Business Management System

Build a command-line application that manages customers, products, stock and sales for a small business, saves everything to JSON files and reports on sales and inventory. The full brief is in Module 02, Lesson 20.

## Get started

1. Install Python 3.10 or later, then `pip install -r requirements.txt`.
2. Run the tests: `python -m pytest`. They fail at first, because the methods in `services/business_system.py` raise `NotImplementedError`.
3. Implement the methods one test at a time. Start with customers, then products and stock, then sales, reports and saving.
4. Build the menu in `main.py` so a person can use every feature. Run it with `python main.py`.

## Structure

```text
main.py                       menu (calls BusinessSystem)
models/                       Customer, Product and Transaction classes
services/business_system.py   the interface the tests use
storage/                      where your JSON files are saved
utils/                        validation and formatting helpers
sample_data/                  products and customers you can import for testing by hand
tests/                        public tests
```

You may add more service modules, as the brief suggests (`customer_service.py`, `inventory_service.py` and so on), and have `BusinessSystem` call them. Keep the `BusinessSystem` method names and arguments exactly as they are: the automated grader uses them.

## Rules the tests check

- IDs are unique. A duplicate customer or product ID raises `ValueError`.
- Invalid input raises `ValueError` with a helpful message: empty names, emails without `@`, negative prices, negative stock and quantities that are not positive.
- A sale either succeeds completely or changes nothing. If any item in a sale is invalid or short of stock, no stock changes and no transaction is recorded.
- `save()` writes JSON. Creating a new `BusinessSystem` with the same folder restores everything, including past sales.
- Reports are calculated from the stored data, never typed in.

## How it is assessed

- Public tests: the twelve scenarios in the brief.
- Hidden tests: more edge cases, including failed sales that must not change stock, restarting the application and reports on random data.
- Code review against the rubric (object-oriented design, persistence, error handling, structure and Git history) and a short explanation of your code.
