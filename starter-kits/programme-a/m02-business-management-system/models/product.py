class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def add_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.stock += quantity

    def remove_stock(self, quantity):
        if quantity <= 0 or quantity > self.stock:
            raise ValueError("Invalid stock quantity")
        self.stock -= quantity

    # TODO: add to_dict() and from_dict() like Customer, so products can be saved.

    def __repr__(self):
        return f"Product({self.product_id!r}, {self.name!r}, stock={self.stock})"
