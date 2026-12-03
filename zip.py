#zip stops at the shortest sequence
names = ["Hermoine", "Harry", "Ron", "Draco"]
houses= ["Gryffindor", "Gryffindor", "Gryffindor"]

for name, house in zip(names, houses):
    print(name, "-", house)