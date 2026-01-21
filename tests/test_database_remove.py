from PersonDatabase import PersonDatabase
from Person import Person
from Name import Name


def test_remove_existing_person():
    db = PersonDatabase()
    p = Person(Name("Brown", "Mike"), "05.05.2005")
    db.add(p)

    db.remove_person("Brown", "Mike")
    assert len(db.person_dict) == 0

def test_remove_non_existing_person():
    db = PersonDatabase()

    db.remove_person("Brown", "Mike")
    assert len(db.person_dict) == 0