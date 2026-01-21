from Person import Person
from Name import Name
from datetime import datetime, timedelta


def test_age_birthday_today():
    today = datetime.today().strftime("%d.%m.%Y")
    p = Person(Name("Test", "Today"), today)
    assert p.age() == 0


def test_age_one_day_old():
    yesterday = (datetime.today() - timedelta(days=1)).strftime("%d.%m.%Y")
    p = Person(Name("Test", "Yesterday"), yesterday)
    assert p.age() == 0


def test_age_normal_past():
    p = Person(Name("Doe", "John"), "01.01.2000")
    assert p.age() >= 24


def test_age_very_old_person():
    p = Person(Name("Old", "Person"), "01.01.1900")
    assert p.age() > 100
