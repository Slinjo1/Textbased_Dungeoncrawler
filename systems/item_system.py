
from data.items import item_templates
from systems.inventory_system import (
    get_copy_number,
    select_inventory_item
)


def create_item(item_name, game, stats=None):

    if item_name not in item_templates:
        raise ValueError(
            f"Unknown item template: '{item_name}'."
        )

    template = item_templates[item_name]
    item_stats = template["stats"].copy()

    if stats is not None:
        item_stats.update(stats)

    item = {
        "id": game.generate_id(),
        "name": item_name,
        "use_effect": template["use_effect"],
        "stats": item_stats,
        "state": template["state"],
        "enchantments": template["enchantments"].copy(),
        "tags": template["tags"].copy()
    }

    return item


def inspect_item(item_spec, inventory):
    item_data = select_inventory_item(
        item_spec, "inspect", inventory
    )

    if item_data is None:
        return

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


def use(item_spec, inventory):
    item_instance = select_inventory_item(
        item_spec, "use", inventory
    )

    if item_instance:
        print(item_instance["use_effect"])
