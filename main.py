import sys
from src.models.person import Person
from src.services.family_tree import FamilyTree
from src.handlers.file_handler import process_file

def initialize_family(tree):
    king = Person("KingArthur", "Male")
    queen = Person("QueenMargaret", "Female")

    king.spouse = queen
    queen.spouse = king

    tree.add_person(king)
    tree.add_person(queen)

def main():
    if len(sys.argv) < 2:
        print("Usage: python src/main.py input.txt")
        return

    file_path = sys.argv[1]

    tree = FamilyTree()
    initialize_family(tree)

    process_file(file_path, tree)

if __name__ == "__main__":
    main()
