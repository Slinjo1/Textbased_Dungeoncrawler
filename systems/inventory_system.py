
# Formats the inventory, showing copy numbers only for duplicate item names.
def format_inventory(inventory):
    # Show an empty bracket pair when the player owns no items.
    if not inventory:
        return "[ ]"

    labels = []
    for item in inventory:
        name = item["name"]
        copy_number = get_copy_number(item, inventory)
        if copy_number is not None:
            name = f"{name} {copy_number}"
        labels.append(name)

    return "[" + ", ".join(labels) + "]"

# Returns a copy number only for selecting among currently owned duplicates.
# The number is calculated dynamically and is never stored on the item.
def get_copy_number(item, inventory):
    matching_items = [
        owned_item for owned_item in inventory
        if owned_item["name"] == item["name"]
    ]
    if len(matching_items) == 1:
        return None

    for copy_number, owned_item in enumerate(matching_items, start=1):
        if owned_item is item:
            return copy_number
    return None

# Finds an inventory item by name and, when needed, its copy number.
def select_inventory_item(item_spec, action, inventory):
    # Treat a final numeric word as the requested copy number.
    parts = item_spec.rsplit(" ", 1)
    item_name = parts[0].strip().lower()
    copy_number = None
    if len(parts) == 2 and parts[1].isdigit():
        copy_number = int(parts[1])

    # Limit selection to owned copies whose names match the requested item.
    matching_items = [
        item for item in inventory if item["name"] == item_name
    ]
    # Stop when the requested item is not in the inventory.
    if not matching_items:
        print(f"You don't have a {item_name} in your inventory.")
        return None

    # Require a copy number if more than one matching item is owned.
    if copy_number is None:
        if len(matching_items) > 1:
            # Show valid commands so the player can choose a specific copy.
            choices = ", ".join(
                f"{action} {item_name} {get_copy_number(item, inventory)}"
                for item in matching_items
            )
            print(f"Please specify which {item_name} to {action}: {choices}.")
            return None
        # A name alone is sufficient when there is only one matching copy.
        return matching_items[0]

    # Copy numbers do not apply while only one kind of this item is owned.
    if len(matching_items) == 1:
        print(f"No copy number is needed for {item_name}.")
        return matching_items[0]

    # Return the matching numbered copy if it exists.
    for item in matching_items:
        if get_copy_number(item, inventory) == copy_number:
            return item

    # Report valid copy numbers when the requested number is not owned.
    available_numbers = ", ".join(
        str(get_copy_number(item, inventory)) for item in matching_items
    )
    print(
        f"You don't have {item_name} {copy_number} in your inventory. "
        f"Available numbers: {available_numbers}."
    )
    return None

def get(item, rooms, currentroom, inventory):
    room_items = rooms[currentroom]["items"]
    # Find the existing item instance in the room.
    item_instance = next(
        (room_item for room_item in room_items if room_item["name"] == item),
        None
    )
    if item_instance is None:
        print(f"{item} is not in this room.")
        return

    # Move the instance into the inventory so its ID and stats are preserved.
    inventory.append(item_instance)
    room_items.remove(item_instance)
    item_label = item
    copy_number = get_copy_number(item_instance, inventory)
    if copy_number is not None:
        item_label = f"{item} {copy_number}"
    print(f"{item_label} has been added to your inventory.")


def drop(item_spec, rooms, currentroom, inventory):
    item = select_inventory_item(item_spec, "drop", inventory)

    if item is None:
        return

    inventory.remove(item)
    rooms[currentroom]["items"].append(item)

    print(f"You dropped {item['name']}.")