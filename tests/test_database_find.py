from PersonDatabase import PersonDatabase
from Person import Person
from Name import Name


def test_find_existing_person():
    db = PersonDatabase()
    p = Person(Name("Smith", "Anna"), "10.10.1999")
    db.add(p)
    assert db.find_person("Smith", "Anna") == p


def test_find_non_existing_person():
    db = PersonDatabase()
    assert db.find_person("Nobody", "Here") is None
