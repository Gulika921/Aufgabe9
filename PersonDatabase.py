from Person import Person
from Name import Name
import csv
import os

def download(file):
    person_database = PersonDatabase()
    if os.path.exists(file):
       with open(file, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(file)
        for i in reader:
            surname, name, birthday = "".join(i).split(';')
            person_database.add(Person(Name(surname, name), birthday))
    return person_database


class PersonDatabase:
    def __init__(self):
        self.person_dict = {}

    def empty(self):
        self.person_dict.clear()

    def add(self, person):
        if self.find_person(person.name.surname, person.name.name):
            raise ValueError()
        self.person_dict[person.name] = person

    def find_person(self, f_surname, f_name):
        for name, person in self.person_dict.items():
            if name == Name(f_surname, f_name):
                return person
        return None

    def remove_person(self, r_surname, r_name):
        person_to_remove = self.find_person(r_surname, r_name)
        if person_to_remove:
            del self.person_dict[person_to_remove.name]

    def save(self, file):
        with open(file, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile, delimiter=';')
            writer.writerow(['Name', 'Vorname', 'Geburtstag'])
            for name, person in self.person_dict.items():
                objects = [name.surname, name.name, person.birthday]
                writer.writerow(objects)