class Student:
    def __init__(self, name):
        self.name = name
        self.all_students.append(name) 
        
    all_students = []

    @classmethod
    def total(cls):
        return len(cls.all_students)

Student("Amir")
Student("Lina")
print(Student.total())
print(Student.all_students)