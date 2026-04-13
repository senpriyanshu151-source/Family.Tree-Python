def process_file(file_path, tree):
    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split()

            if not parts:
                continue

            if parts[0] == "ADD_CHILD":
                print(tree.add_child(parts[1], parts[2], parts[3]))
            elif parts[0] == "GET_RELATIONSHIP":
                print(tree.get_relationship(parts[1], parts[2]))
