
students=[
    {"name": "Hermoine", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

gryffindors=[
    student["name"] for student in students if student["house"] == "Gryffindor" #this adds students eith gryffindor inside the list
]


for gryffindor in sorted(gryffindors):
    print(gryffindor)