class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender
        self.mother = None
        self.father = None
        self.spouse = None
        self.children = []

    def add_child(self, child):
        self.children.append(child)
