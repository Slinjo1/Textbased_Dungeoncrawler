from data.items import item_templates
from systems.inventory_system import (
    get_copy_number,
    select_inventory_item
)

next_item_id = 1

# Creates an item instance from its template, with optional per-instance stat overrides.
def create_item(item_name, stats=None):
    global next_item_id

    # Look up the base properties that all copies of this item share.
    template = item_templates[item_name]

    # Store separate copies of mutable template values so items can vary independently.
    item_stats = template["stats"].copy()
    if stats is not None:
        item_stats.update(stats)

    item = {
        "id": next_item_id,
        "name": item_name,
        "use_effect": template["use_effect"],
        "stats": item_stats,
        "state": template["state"],
        "enchantments": template["enchantments"].copy(),
        "tags": template["tags"].copy()
    }
    # Reserve the ID for this item and advance the counter for the next one.
    next_item_id += 1
    return item

# Shows the details of the selected item copy in the player's inventory.
def inspect_item(item_spec, inventory):
    # Resolve the requested item and copy number using the shared selector.
    item_data = select_inventory_item(item_spec, "inspect", inventory)

    # The selector already reports why it could not find a matching item.
    if item_data is None:
        return

    # Include the copy number in the heading only when this item has duplicates.
    item_label = item_data["name"].title()
    copy_number = get_copy_number(item_data, inventory)
    if copy_number is not None:
        item_label = f"{item_label} {copy_number}"
    print(f"\n{item_label}:")
    print(f"Use: {item_data['use_effect']}")
    print(f"Stats: {item_data['stats'] or 'None'}")
    print(f"State: {item_data['state']}")
    print(f"Enchantments: {', '.join(item_data['enchantments']) or 'None'}")
    print(f"Tags: {', '.join(item_data['tags']) or 'None'}")

# Uses the chosen inventory item and performs any item-specific action.
def use(item_spec, inventory):
    # Resolve the name/number to one owned item; duplicated names need a number.
    item_instance = select_inventory_item(item_spec, "use", inventory)
    if item_instance:
        # Print the item's effect text.
        print(item_instance["use_effect"])
        # The map item has an additional action that displays the dungeon layout.