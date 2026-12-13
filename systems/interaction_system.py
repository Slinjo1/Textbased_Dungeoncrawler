def find_object(object_name, room):
    object_name = object_name.strip().lower()

    for obj in room["objects"]:
        if obj["name"].lower() == object_name:
            return obj

    return None


def inspect_object(object_name, room):
    obj = find_object(object_name, room)

    if obj is None:
        print(f"There is no {object_name} here.")
        return

    print(f"\n{obj['name'].title()}:")
    print(obj["description"])

    if obj["template"] == "wooden_chest":
        if obj["locked"]:
            print("It is locked.")
        else:
            print("It is unlocked.")


def open_object(object_name, room):
    obj = find_object(object_name, room)

    if obj is None:
        print(f"There is no {object_name} here.")
        return

    if obj["template"] == "wooden_chest":
        if obj["locked"]:
            print(f"The {obj['name']} is locked.")
            return

        if not obj["contents"]:
            print(f"The {obj['name']} is empty.")
            return

        contents = ", ".join(obj["contents"])
        print(f"Inside the {obj['name']} you see: {contents}")
        return

    print(f"You don't know how to open the {obj['name']}.")