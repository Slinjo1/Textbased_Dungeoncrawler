"""Coordinate-based tactical combat and enemy AI."""
from data.campaign import ENEMIES
from systems.rpg_world import move_position
def adjacent(a,b): return abs(a[0]-b[0])+abs(a[1]-b[1])==1
def living_enemies(room): return [e for e in room["entities"] if e["type"]=="enemy" and e.get("alive")]
def enemy_turn(game,room):
    for enemy in living_enemies(room):
        if not enemy.get("alert"):
            if abs(enemy["x"]-game.position[0])+abs(enemy["y"]-game.position[1])<=3: enemy["alert"]=True
            else: continue
        if adjacent((enemy["x"],enemy["y"]),game.position):
            damage=max(1,ENEMIES[enemy["kind"]]["damage"]-game.player["defense"])
            game.player["health"]=max(0,game.player["health"]-damage)
            print(f'{enemy["name"]} hits you for {damage} damage.')
        else:
            dx=0 if enemy["x"]==game.position[0] else (1 if game.position[0]>enemy["x"] else -1)
            dy=0 if enemy["y"]==game.position[1] else (1 if game.position[1]>enemy["y"] else -1)
            choices=[(dx,0),(0,dy)] if abs(enemy["x"]-game.position[0])>=abs(enemy["y"]-game.position[1]) else [(0,dy),(dx,0)]
            for mx,my in choices:
                if mx or my:
                    pos,ok=move_position(room,[enemy["x"],enemy["y"]],mx,my)
                    if ok: enemy["x"],enemy["y"]=pos; break
def attack(game,room,target_name=None):
    enemies=living_enemies(room)
    if not enemies: print("There is no enemy here."); return False
    target=next((e for e in enemies if target_name is None or target_name.lower() in e["name"].lower()),None)
    if not target: print("No such enemy here."); return False
    weapon=game.equipment.get("weapon"); damage=game.player["strength"]//2+(weapon.get("stats",{}).get("damage",0) if weapon else 1)
    distance=abs(target["x"]-game.position[0])+abs(target["y"]-game.position[1])
    weapon_range=weapon.get("stats",{}).get("range",1) if weapon else 1
    if distance>weapon_range: print("Enemy out of range. Move closer or equip a ranged weapon."); return False
    damage=max(1,damage-ENEMIES[target["kind"]]["defense"]); target["health"]-=damage
    print(f"You hit {target['name']} for {damage} damage.")
    if target["health"]<=0:
        target["alive"]=False; info=ENEMIES[target["kind"]]
        game.player["gold"]+=info["gold"]; game.gain_xp(info["xp"])
        for key,count in info["drops"]: game.add_item(key,count)
        game.quest_progress(target["kind"],1); print(f"{target['name']} is defeated. You find {info['gold']} gold.")
    else: enemy_turn(game,room)
    return True
def flee(game,room):
    print("You retreat carefully. Enemies may follow."); enemy_turn(game,room)