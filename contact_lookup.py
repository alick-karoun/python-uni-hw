contact= {
    "Ana" : ["555-0101", "5550199"],
    "Marco" : ["555-0147"],
    "Lily" : ["555-0163", "555-0170"],
}

while True:
    name= input("Look up a name (Enter to quit): ")
    if name == "":
        break
    if name in contact:
        numbers = ", ".join(contact[name]) #puts 2 strings together
        print(f"{name}: {numbers}")
    else:
        print(f"{name} is not in the contact book")
