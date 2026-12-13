"""World hierarchy, rooms, coordinates and ASCII rendering."""
from copy import deepcopy
from data.campaign import ROOMS, NPCS, ENEMIES

def build_world():
    rooms={}
    for name,definition in ROOMS.items():
        rooms[name]={**deepcopy(definition),"items":[],"objects":[],"entities":[],"visited":False}
    rooms["Village Square"]["items"]=["field_journal","healing_potion"]
    rooms["Market"]["items"]=["herb"]
    rooms["Whispering Woods"]["items"]=["wood","herb"]
    rooms["Archive"]["items"]=["ancient_note","old_key"]
    rooms["Observatory"]["items"]=["crown_shard"]
    rooms["Village Square"]["objects"]=[{"name":"Fountain","kind":"fountain","description":"Clear water bubbles from a carved stone basin."}]
    rooms["Archive"]["objects"]=[{"name":"Sealed coffer","kind":"chest","locked":True,"key":"old_key","contents":["ether_crystal"]}]
    rooms["Smithy"]["objects"]=[{"name":"Forge","kind":"station","station":"smithy","description":"A hot forge for crafting equipment."}]
    for name,data in NPCS.items():
        rooms[data["room"]]["entities"].append({"type":"npc","name":name,"x":3,"y":2,"alive":True})
    for room,kind in [("Old Road","bandit"),("Whispering Woods","wolf"),("Ruined Gate","bandit"),("Sunken Courtyard","sentinel"),("Observatory","sentinel")]:
        rooms[room]["entities"].append({"type":"enemy","kind":kind,"name":ENEMIES[kind]["name"],"x":4,"y":2,"alive":True,"health":ENEMIES[kind]["health"],"alert":False})
    return rooms

def render_room(room,position,combat=False):
    grid=[list(row) for row in room["map"]]
    x,y=position
    if 0<=y<len(grid) and 0<=x<len(grid[y]): grid[y][x]="@"
    for e in room["entities"]:
        if e.get("alive"):
            x,y=e["x"],e["y"]
            if 0<=y<len(grid) and 0<=x<len(grid[y]): grid[y][x]="E" if e["type"]=="enemy" else "N"
    print("\\n".join("".join(row) for row in grid))
    print("@ you | E enemy | N character | # wall")

def move_position(room,position,dx,dy):
    x,y=position; nx,ny=x+dx,y+dy; grid=room["map"]
    if ny<0 or ny>=len(grid) or nx<0 or nx>=len(grid[ny]) or grid[ny][nx]=="#": return position,False
    if any(e.get("alive") and e["x"]==nx and e["y"]==ny for e in room["entities"]): return position,False
    return [nx,ny],True

def world_path_summary():
    return "Kingdom of Aster -> Brackenford -> Old Road -> Whispering Woods -> Ruined Gate -> Sunken Courtyard -> Archive -> Observatory"