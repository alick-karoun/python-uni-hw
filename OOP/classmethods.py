import random

class Hat:
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"] #this instead of def __init__

    @classmethod
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))


hat=Hat()
hat.sort("harry")