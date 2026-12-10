class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def to_dict(self):
        return {"customer_id": self.customer_id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(data["customer_id"], data["name"], data["email"])

    def __repr__(self):
        return f"Customer({self.customer_id!r}, {self.name!r})"
