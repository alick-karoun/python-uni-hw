class ShoppingCart:
    def __init__(self, items):
        self.items=items
    def total(self):
        return sum(items["price"]) for item in self.items

    @staticmethod
    def apply_discount(amount, percent):
        return amount * (1- percent /100)

items = [{"name": "Pen", "price": 2}, {"name": "Mug", "price": 8}]
cart = ShoppingCart(items)
print(cart.total())
print(ShoppingCart.apply_discount(cart.total(), 10))

