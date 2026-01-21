import pytest
from PersonDatabase import PersonDatabase
from Person import Person
from Name import Name


def test_add_person_empty_db():
    db = PersonDatabase()
    p = Person(Name("Doe", "John"), "01.01.2000")
    db.add(p)
    assert len(db.person_dict) == 1


def test_add_duplicate_person():
    db = PersonDatabase()
    p = Person(Name("Doe", "John"), "01.01.2000")
    db.add(p)
    with pytest.raises(ValueError):
        db.add(p)
