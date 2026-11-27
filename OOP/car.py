class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def __str__(self):
        return f"{self.year} {self.make} {self.year}"

    @classmethod
    def from_dict(cls,data):
        return cls(data["make"], data ["model"], data["year"])

data = {"make": "Toyota", "model": "Corolla", "year":2022}
car=Car.from_dict(data)
print(car)

    