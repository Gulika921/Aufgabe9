class Name:
    def __init__(self, surname, name):
        self.surname = surname
        self.name = name

    def __eq__(self, other):
        return self.surname == other.surname and self.name == other.name

    def __hash__(self):
        return hash((self.surname, self.name))


