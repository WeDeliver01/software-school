"""The interface the automated tests use. Keep every method name and argument.

The menu in main.py should call these methods too, so the program a user sees
and the program the tests check are the same program.
"""

from models.customer import Customer
from models.product import Product
from models.transaction import Transaction


class BusinessSystem:
    def __init__(self, data_dir="storage"):
        """Load any saved customers, products and transactions from data_dir.
        A missing folder or missing files mean an empty business, not an error."""
        self.data_dir = data_dir
        self.customers = {}
        self.products = {}
        self.transactions = []
        # TODO: load saved data

    # customers ------------------------------------------------------------

    def register_customer(self, customer_id, name, email):
        """Create and return a Customer. Raise ValueError if the ID is already
        used, the name is empty or the email has no '@'."""
        raise NotImplementedError

    def get_customer(self, customer_id):
        """Return the Customer with this ID, or None if there is none."""
        raise NotImplementedError

    def search_customers(self, text):
        """Return a list of customers whose ID or name contains text,
        ignoring upper and lower case. Return an empty list if none match."""
        raise NotImplementedError

    # products and stock ----------------------------------------------------

    def create_product(self, product_id, name, price, stock=0):
        """Create and return a Product. Raise ValueError for a duplicate ID,
        an empty name, a negative price or negative stock."""
        raise NotImplementedError

    def get_product(self, product_id):
        raise NotImplementedError

    def add_stock(self, product_id, quantity):
        """Raise ValueError for an unknown product or a quantity that is not positive."""
        raise NotImplementedError

    def remove_stock(self, product_id, quantity):
        raise NotImplementedError

    # sales -----------------------------------------------------------------

    def record_sale(self, customer_id, items):
        """Record a sale and return the Transaction.

        items is a list of (product_id, quantity) pairs. Raise ValueError for an
        unknown customer or product, a quantity that is not positive or not
        enough stock. If any item is invalid, no stock may change at all.
        Transaction IDs are assigned by the system and never reused."""
        raise NotImplementedError

    # reports ---------------------------------------------------------------

    def sales_report(self):
        """Return a dict with these keys:
        transactions: number of sales
        revenue: total value of all sales
        units_sold: total quantity of all items sold
        by_product: {product_id: {"units": quantity sold, "revenue": value}}"""
        raise NotImplementedError

    def inventory_report(self, low_stock_level=5):
        """Return a dict with these keys:
        products: number of products
        total_units: units in stock across all products
        stock_value: sum of price times stock
        low_stock: sorted list of product IDs with stock at or below low_stock_level"""
        raise NotImplementedError

    # persistence -------------------------------------------------------------

    def save(self):
        """Write customers, products and transactions to JSON files in data_dir."""
        raise NotImplementedError
