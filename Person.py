from datetime import datetime
from datetime import date

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

class Person:
    date_format = '%d.%m.%Y'

    def __init__(self, name, birthday):
        self.name = name
        self.birthday = birthday

    def __str__(self):
        return f"My name is %s %s. I was born on {self.birthday}." % (self.name.surname, self.name.name)

    def __repr__(self):
        print(self.__str__())

    def age(self):
        date_of_birthday = datetime.strptime(self.birthday, self.date_format)
        difference = datetime.now() - date_of_birthday
        difference_in_years = (difference.days + difference.seconds/86400)/365.2425
        return int(difference_in_years)

    def next_birthday(self):
        birthday = datetime.strptime(self.birthday, self.date_format)
        today = datetime.today()
        year = today.year
        if birthday.month == 2 and birthday.day == 29:
            while datetime(year, 2, 28, 23, 59) <= today or not is_leap(year):
                year += 1
            return date(year, 2, 29)

        if birthday.replace(year=today.year) <= today:
             year += 1
        return date(year, birthday.month, birthday.day)

# person1 = Person("Gulika", "Gleb", "26.02.2004")
# person1.__repr__()
# print(person1.age())
# print(person1.next_birthday())
