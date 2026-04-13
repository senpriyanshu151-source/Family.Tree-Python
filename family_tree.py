from src.models.person import Person

class FamilyTree:
    def __init__(self):
        self.members = {}

    def add_person(self, person):
        self.members[person.name] = person

    def get_person(self, name):
        return self.members.get(name)

    def add_child(self, mother_name, child_name, gender):
        mother = self.get_person(mother_name)

        if not mother:
            return "PERSON_NOT_FOUND"

        if mother.gender != "Female":
            return "CHILD_ADDITION_FAILED"

        child = Person(child_name, gender)
        child.mother = mother

        if mother.spouse:
            child.father = mother.spouse

        mother.add_child(child)

        if mother.spouse:
            mother.spouse.add_child(child)

        self.add_person(child)

        return "CHILD_ADDITION_SUCCEEDED"

    def get_siblings(self, person):
        if not person.mother:
            return []
        return [c for c in person.mother.children if c.name != person.name]

    def get_sons(self, person):
        return [c for c in person.children if c.gender == "Male"]

    def get_daughters(self, person):
        return [c for c in person.children if c.gender == "Female"]

    def get_maternal_aunt(self, person):
        if not person.mother or not person.mother.mother:
            return []
        grandmother = person.mother.mother
        return [c for c in grandmother.children if c.gender == "Female" and c != person.mother]

    def get_paternal_uncle(self, person):
        if not person.father or not person.father.mother:
            return []
        grandmother = person.father.mother
        return [c for c in grandmother.children if c.gender == "Male" and c != person.father]

    def get_relationship(self, name, relation):
        person = self.get_person(name)

        if not person:
            return "PERSON_NOT_FOUND"

        mapping = {
            "Siblings": self.get_siblings,
            "Son": self.get_sons,
            "Daughter": self.get_daughters,
            "Maternal-Aunt": self.get_maternal_aunt,
            "Paternal-Uncle": self.get_paternal_uncle,
        }

        func = mapping.get(relation)

        if not func:
            return "NONE"

        result = func(person)

        if not result:
            return "NONE"

        return " ".join([p.name for p in result])
