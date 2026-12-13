"""Reusable inventory, effects, quest, crafting, trade and journal actions."""
from data.campaign import ITEMS,RECIPES
def add_item(game,key,count=1):
    if key not in ITEMS: print(f"Unknown item: {key}"); return
    for _ in range(count):
        game.inventory.append({"id":game.new_id(),"key":key,"name":ITEMS[key]["name"],"custom_name":None,"durability":100,"stats":{k:v for k,v in ITEMS[key].items() if k in ("damage","defense","range")}})
    print(f"Added {count} x {ITEMS[key]['name']}.")
def label(item): return item.get("custom_name") or item["name"]
def find_item(game,spec):
    matches=[i for i in game.inventory if spec.lower() in label(i).lower() or spec.lower()==i["key"]]
    if len(matches)>1: print("Ambiguous item: "+", ".join(f'{label(i)} ID {i["id"]}' for i in matches)); return None
    return matches[0] if matches else None
def use_item(game,spec):
    item=find_item(game,spec)
    if not item: print("You don't have that item."); return False
    data=ITEMS[item["key"]]
    if data.get("heal"):
        old=game.player["health"]; game.player["health"]=min(game.player["max_health"],old+data["heal"])
        if old==game.player["health"]: print("Health is already full."); return False
        game.inventory.remove(item); print(f"Restored {game.player['health']-old} health.")
    elif data.get("mana"):
        old=game.player["mana"]; game.player["mana"]=min(game.player["max_mana"],old+data["mana"])
        game.inventory.remove(item); print(f"Restored {game.player['mana']-old} mana.")
    elif item["key"]=="field_journal":
        game.journal_access=True; show_journal(game)
    elif item["key"]=="ancient_note":
        print(data["description"]); game.journal.append("Archive note: The Crown shard is beneath the Observatory."); game.quest_progress("ancient_note",1)
    elif data["kind"]=="weapon": game.equipment["weapon"]=item; print(f"Equipped {label(item)}.")
    elif data["kind"]=="armor": game.equipment["armor"]=item; game.player["defense"]=data.get("defense",0); print(f"Equipped {label(item)}.")
    elif item["key"]=="old_key": print("This key may unlock the Archive coffer. Try: unlock coffer.")
    else: print(data.get("description","You examine the item."))
    return True
def drop_item(game,spec):
    item=find_item(game,spec)
    if not item: print("You don't have that item."); return
    if item in game.equipment.values(): print("Unequip it before dropping it."); return
    game.inventory.remove(item); game.rooms[game.current_room]["items"].append(item)
    if item["key"]=="field_journal" and not any(i["key"]=="field_journal" for i in game.inventory):
        game.journal_access=False
        print("Without the physical journal, you cannot access your collected notes.")
    print(f"Dropped {label(item)}. Unique ID {item['id']} retained.")
def rename_item(game,spec,new_name):
    item=find_item(game,spec)
    if not item: print("You don't have that item."); return
    item["custom_name"]=new_name.strip()[:40]; print("Renamed to "+label(item))
def show_inventory(game):
    if not game.inventory: print("Inventory empty."); return
    for i in game.inventory: print(f'ID {i["id"]}: {label(i)}'+(" [equipped]" if i in game.equipment.values() else ""))
    print(f"Gold: {game.player['gold']}")
def show_journal(game):
    if not game.journal_access: print("You need your physical journal."); return
    print("=== FIELD JOURNAL ===")
    for entry in game.journal: print("- "+entry)
    for q in game.quests.values(): print(f'{q["title"]}: {q["status"]} ({q["progress"]}/{q["required"]})')
def add_note(game,note):
    if not game.journal_access: print("You need to carry the journal."); return
    game.journal.append("Personal note: "+note[:200]); print("Note added.")
def quest_progress(game,target,amount=1):
    for q in game.quests.values():
        if q["status"]=="active" and q["target"]==target:
            q["progress"]=min(q["required"],q["progress"]+amount)
            if q["progress"]>=q["required"]: q["status"]="ready"
            print(f'Quest update: {q["title"]} ({q["progress"]}/{q["required"]}).')
def accept_quest(game,key):
    q=game.quests.get(key)
    if not q: print("Unknown quest."); return
    if q["status"]!="available": print("Quest unavailable."); return
    q["status"]="active"; print(f'Accepted {q["title"]}: {q["description"]}')
def complete_quest(game,key):
    q=game.quests.get(key)
    if not q or q["status"]!="ready": print("Quest objective not complete."); return
    q["status"]="completed"; r=q["reward"]; game.gain_xp(r["xp"]); game.player["gold"]+=r["gold"]
    for item in r["items"]: add_item(game,item)
    print(f'Completed {q["title"]}: {r["xp"]} XP and {r["gold"]} gold.')
def craft(game,key):
    recipe=RECIPES.get(key)
    if not recipe: print("Unknown recipe. Type recipes."); return
    if recipe["station"]=="smithy" and game.current_room!="Smithy": print("You need the Smithy."); return
    for item,count in recipe["requires"].items():
        if sum(i["key"]==item for i in game.inventory)<count: print(f"Missing {count} x {ITEMS[item]['name']}."); return
    for item,count in recipe["requires"].items():
        for owned in [i for i in game.inventory if i["key"]==item][:count]: game.inventory.remove(owned)
    add_item(game,recipe["creates"],recipe["count"]); game.advance_time()
def trade(game,action,key,count=1):
    if game.current_room not in ("Market","Tavern"): print("No merchant is available here."); return
    if key not in ITEMS: print("Unknown item."); return
    price=max(1,ITEMS[key]["value"])
    if action=="buy":
        if game.player["gold"]<price*count: print("Not enough gold."); return
        game.player["gold"]-=price*count; add_item(game,key,count)
    else:
        owned=[i for i in game.inventory if i["key"]==key][:count]
        if len(owned)<count: print("Not enough items to sell."); return
        for i in owned: game.inventory.remove(i)
        earned=max(1,price//2)*count; game.player["gold"]+=earned; print(f"Sold for {earned} gold.")