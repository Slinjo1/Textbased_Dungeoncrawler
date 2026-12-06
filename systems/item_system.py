from data.items import item_templates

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