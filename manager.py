class Employee:
    def __init__(self, name, salary):
        self.name=name
        self.salary=salary
    def to_dict(self):
        return {"name": ... , "salary" : ... }

class Manager(Employee):
    def __init__(self, name,salary, bonus):
        super().__init__(name)
        super().__init__(salary)
        self.bonus=bonus
    
    data=super().to_dict(["bonus"]== ...)

m=Manager("Dana", 6000, 1200)
m.to_dict()