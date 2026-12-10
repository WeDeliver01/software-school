class Transaction:
    def __init__(self, transaction_id, customer):
        self.transaction_id = transaction_id
        self.customer = customer
        self.items = []

    def add_item(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Invalid quantity")
        if quantity > product.stock:
            raise ValueError("Insufficient stock")
        self.items.append({"product": product, "quantity": quantity})

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["product"].price * item["quantity"]
        return total

    # TODO: add to_dict() and from_dict(). Save product IDs and quantities, not
    # whole Product objects, and the price at the time of the sale.
