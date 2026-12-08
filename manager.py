class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
    def to_dict(self):
        return {"name": self.name , "salary" : ... }

class Manager(Employee):
    def __init__(self, name,salary, bonus):
        super().__init__(name, salary)
        self.bonus=bonus
    def to_dict(self):
        data=super().to_dict()
        data["bonus"] = self.bonus
        return data

m=Manager("Dana", 6000, 1200)
print(m.to_dict())