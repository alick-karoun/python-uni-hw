class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other): #other is w2 and self is w2
        merged=dict(self.balance)
        for currency, amount in other.balance.items():
            merged[currency] = merged.get(currency,0) + amount
        return Wallet(merged)

    def __str__(self):
        return str(self.balance)

w1 = Wallet({"USD": 50, "EUR": 20})
w2 = Wallet({"USD": 50 , "EUR": 10})
print(w1+w2)