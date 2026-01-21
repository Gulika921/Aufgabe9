from Person import Person
from Name import Name
from datetime import datetime


def test_next_birthday_future_this_year():
    today = datetime.today()
    future = today.replace(day=today.day + 1).strftime("%d.%m.%Y")
    p = Person(Name("Future", "ThisYear"), future)
    assert p.next_birthday().year == today.year


def test_next_birthday_already_passed():
    p = Person(Name("Past", "Person"), "01.01.2000")
    assert p.next_birthday().year >= datetime.today().year


def test_next_birthday_today():
    today = datetime.today().strftime("%d.%m.%Y")
    p = Person(Name("Today", "Born"), today)
    assert p.next_birthday().year >= datetime.today().year


def test_next_birthday_feb_29():
    p = Person(Name("Leap", "Year"), "29.02.2000")
    next_bd = p.next_birthday()
    assert next_bd.month == 2
    assert next_bd.day == 29
