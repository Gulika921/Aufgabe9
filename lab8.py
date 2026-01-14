from Name import Name
from Person import Person
from PersonDatabase import download

personal_database = download("../files/datei.csv")

while True:
    choice = input(
        "\nSelect an action:\n"
        " 1 - Create person and add to list\n"
        " 2 - Clear list\n"
        " 3 - Find person\n"
        " 4 - Remove person\n"
        " 5 - Print the list\n"
        " 6 - Save file\n"
        " 7 - Stop\n> "
    )

    match choice:
        case "1":
            try:
                attributes = input("Enter surname, name and birthday: ").split()
                person = Person(Name(attributes[0], attributes[1]), attributes[2])
                personal_database.add(person)
                print(person)
            except ValueError:
                print("Person already exists")
        case "2":
            personal_database.empty()
            print(f"The database was cleared")
        case "3":
            attributes_to_find = input("Enter person's surname and name to find: ").split()
            print(personal_database.find_person(*attributes_to_find))
        case "4":
            attributes_to_remove = input("Enter person's surname and name to remove: ").split()
            personal_database.remove_person(*attributes_to_remove)
            [print(person.name.surname, person.name.name) for person in personal_database.person_dict.values()]
        case "5":
            print('========Objects========')
            for name, person in personal_database.person_dict.items():
                print(name.surname, name.name, person.birthday)
        case "6":
            personal_database.save("../files/objects.csv")
        case "7":
            break
        case _:
            print("Try one more time")
            continue