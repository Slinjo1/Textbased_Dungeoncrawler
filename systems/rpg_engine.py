"""Central campaign engine for The Ashen Crown."""
import json
from pathlib import Path
from copy import deepcopy
from data.campaign import NPCS,QUESTS,RECIPES
from systems.rpg_world import build_world,render_room,world_path_summary,move_position
from systems.rpg_combat import attack,flee,enemy_turn,living_enemies
from systems import rpg_actions as actions
SAVE_FILE=Path("saves/campaign.json")
class Game:
    def __init__(self):
        self.rooms=build_world(); self.current_room="Village Square"; self.position=[3,4]
        self.player={"health":100,"max_health":100,"mana":40,"max_mana":40,"stamina":50,"max_stamina":50,"level":1,"xp":0,"strength":10,"defense":0,"gold":20}
        self.inventory=[]; self.equipment={"weapon":None,"armor":None}; self.next_id=1
        self.turn=0; self.day=1; self.hour=8; self.journal=[]; self.journal_access=False
        self.quests=deepcopy(QUESTS)
        for q in self.quests.values(): q.update(status="available",progress=0)
        self.events=[]; self.running=True; self.world_simulation="active_location"
        actions.add_item(self,"rusty_sword"); actions.add_item(self,"field_journal"); self.journal_access=True
        self.journal.append("Day 1: I arrived in Brackenford. Elder Mara wants to speak.")
    def new_id(self):
        value=self.next_id; self.next_id+=1; return value
    def add_item(self,key,count=1): actions.add_item(self,key,count)
    def gain_xp(self,amount):
        self.player["xp"]+=amount
        while self.player["xp"]>=self.player["level"]*50:
            self.player["xp"]-=self.player["level"]*50; self.player["level"]+=1
            self.player["max_health"]+=10; self.player["health"]=self.player["max_health"]
            self.player["strength"]+=2; self.player["max_mana"]+=5
            print(f"LEVEL UP! Level {self.player['level']}.")
    def quest_progress(self,target,amount=1): actions.quest_progress(self,target,amount)
    def path_summary(self): return world_path_summary()
    def advance_time(self,cost=1):
        for _ in range(cost):
            self.turn+=1; self.hour+=1
            if self.hour>=24: self.hour=0; self.day+=1
            self.simulate_npcs()
            if self.turn%5==0:
                event={"turn":self.turn,"text":"A cold wind moves through the kingdom."}; self.events.append(event)
                if self.current_room in ("Village Square","Tavern"): print("World event: "+event["text"])
    def simulate_npcs(self):
        if self.world_simulation!="full_world" and self.current_room not in ("Village Square","Market","Tavern","Smithy"): return
        for name,npc in NPCS.items():
            current=next((e for room in self.rooms.values() for e in room["entities"] if e["type"]=="npc" and e["name"]==name),None)
            if not current: continue
            old=npc["schedule"][((self.turn-1)//4)%len(npc["schedule"])]; new=npc["schedule"][(self.turn//4)%len(npc["schedule"])]
            if old!=new:
                for room in self.rooms.values(): room["entities"]=[e for e in room["entities"] if not(e["type"]=="npc" and e["name"]==name)]
                self.rooms[new]["entities"].append({"type":"npc","name":name,"x":3,"y":2,"alive":True})
    def describe(self):
        room=self.rooms[self.current_room]; room["visited"]=True
        print(f"\\n=== {self.current_room} ===\\n{room['description']}")
        if room["items"]: print("On ground: "+", ".join(i["name"] if isinstance(i,dict) else i for i in room["items"]))
        people=[e["name"] for e in room["entities"] if e["type"]=="npc"]; enemies=[e["name"] for e in living_enemies(room)]
        if people: print("People: "+", ".join(people))
        if enemies: print("Threats: "+", ".join(enemies))
        print("Exits: "+", ".join(room["exits"]))
    def take(self,spec):
        room=self.rooms[self.current_room]
        item=next((i for i in room["items"] if spec.lower() in (i["name"] if isinstance(i,dict) else i).lower()),None)
        if item is None: print("That item is not here."); return
        room["items"].remove(item)
        if isinstance(item,str): self.add_item(item); key=item
        else: self.inventory.append(item); key=item["key"]; print(f'Picked up {item["name"]}, ID {item["id"]}.')
        if key=="field_journal": self.journal_access=True
        self.quest_progress(key); self.advance_time()
    def travel(self,direction):
        room=self.rooms[self.current_room]
        if direction not in room["exits"]: print("Cannot go that way."); return
        if living_enemies(room): print("Enemies block your escape. Fight or flee."); return
        self.current_room=room["exits"][direction]; self.position=[3,4]; self.advance_time(); self.describe()
    def talk(self,name):
        entity=next((e for e in self.rooms[self.current_room]["entities"] if e["type"]=="npc" and name.lower() in e["name"].lower()),None)
        if not entity: print("That person is not here."); return
        npc=NPCS[entity["name"]]; print(f'{entity["name"]}: "{npc["dialogue"]}"')
        if entity["name"]=="Mara":
            for key,q in self.quests.items():
                if q["status"]=="available": print(f'Quest available: {key} — {q["title"]}. Use quest accept {key}.')
                elif q["status"]=="ready": print(f'Quest ready to turn in: {key}. Use quest complete {key}.')
        if entity["name"]=="Tovin": print("Trade: buy <item> [count] | sell <item> [count]")
        if entity["name"]=="Bram": print("Craft iron_sword or sturdy_armor here. Type recipes.")
        self.advance_time()
    def save(self):
        SAVE_FILE.parent.mkdir(parents=True,exist_ok=True)
        fields=("rooms","current_room","position","player","inventory","equipment","next_id","turn","day","hour","journal","journal_access","quests","events","world_simulation")
        SAVE_FILE.write_text(json.dumps({k:getattr(self,k) for k in fields},indent=2),encoding="utf-8")
        print(f"Saved to {SAVE_FILE}.")
    def load(self):
        if not SAVE_FILE.exists(): print("No save found."); return
        data=json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        required=("rooms","current_room","position","player","inventory","equipment","next_id","turn","day","hour","journal","journal_access","quests","events","world_simulation")
        if any(k not in data for k in required) or data["current_room"] not in data["rooms"]: raise ValueError("Invalid save file.")
        for k in required: setattr(self,k,data[k])
        for slot in ("weapon","armor"):
            if self.equipment.get(slot):
                self.equipment[slot]=next((i for i in self.inventory if i["id"]==self.equipment[slot]["id"]),None)
        print("Campaign loaded.")
    def status(self):
        p=self.player
        print(f"HP {p['health']}/{p['max_health']} | Mana {p['mana']}/{p['max_mana']} | Stamina {p['stamina']}/{p['max_stamina']}")
        print(f"Level {p['level']} | XP {p['xp']}/{p['level']*50} | Gold {p['gold']} | Day {self.day}, {self.hour:02}:00 | Turn {self.turn}")
        print("Weapon: "+(self.equipment["weapon"]["name"] if self.equipment["weapon"] else "none"))
        print("Armor: "+(self.equipment["armor"]["name"] if self.equipment["armor"] else "none"))
    def help(self):
        print("""look | map | status | inventory | journal | note <text>
go <direction> | move <direction> | get <item> | drop <item> | use <item>
attack [enemy] | flee | talk <name> | interact <object> | unlock <object>
quest | quest accept <id> | quest complete <id> | buy/sell <item> [count]
recipes | craft <recipe> | rest [hours] | save | load | help | quit""")
    def command(self,line):
        p=line.strip().split()
        if not p:return
        cmd=p[0].lower(); arg=" ".join(p[1:])
        if cmd in ("look","l"): self.describe()
        elif cmd=="map": render_room(self.rooms[self.current_room],self.position)
        elif cmd=="status": self.status()
        elif cmd=="inventory": actions.show_inventory(self)
        elif cmd=="journal": actions.show_journal(self)
        elif cmd=="note": actions.add_note(self,arg)
        elif cmd=="go" and arg: self.travel(arg.lower())
        elif cmd=="move" and arg:
            dx,dy={"north":(0,-1),"south":(0,1),"east":(1,0),"west":(-1,0)}.get(arg.lower(),(0,0))
            pos,ok=move_position(self.rooms[self.current_room],self.position,dx,dy)
            if ok:self.position=pos;self.advance_time()
            else:print("You cannot move there.")
        elif cmd=="get" and arg:self.take(arg)
        elif cmd=="drop" and arg:actions.drop_item(self,arg)
        elif cmd=="use" and arg:
            if actions.use_item(self,arg):self.advance_time()
        elif cmd=="rename" and len(p)>=3:actions.rename_item(self,p[1]," ".join(p[2:]))
        elif cmd=="attack":
            if attack(self,self.rooms[self.current_room],arg or None):self.advance_time()
        elif cmd=="flee":flee(self,self.rooms[self.current_room]);self.advance_time()
        elif cmd=="talk" and arg:self.talk(arg)
        elif cmd=="interact" and arg:
            obj=next((o for o in self.rooms[self.current_room]["objects"] if arg.lower() in o["name"].lower()),None)
            print(obj.get("description",obj["name"]) if obj else "Nothing like that is here.")
        elif cmd=="unlock" and arg:
            obj=next((o for o in self.rooms[self.current_room]["objects"] if arg.lower() in o["name"].lower()),None)
            key=next((i for i in self.inventory if i["key"]=="old_key"),None)
            if obj and obj.get("locked") and key:
                obj["locked"]=False;self.inventory.remove(key);self.add_item("ether_crystal");print("The coffer opens.");self.advance_time()
            elif obj and not obj.get("locked"):print("Already unlocked.")
            else:print("You need the correct key and must be near the object.")
        elif cmd=="quest":
            if not arg:
                for k,q in self.quests.items():print(f'{k}: {q["title"]} — {q["status"]} ({q["progress"]}/{q["required"]})')
            elif p[1]=="accept" and len(p)>2:actions.accept_quest(self,p[2])
            elif p[1]=="complete" and len(p)>2:actions.complete_quest(self,p[2])
        elif cmd=="recipes":
            for k,r in RECIPES.items():print(f'{k}: {r["requires"]} (station: {r["station"]})')
        elif cmd=="craft" and arg:actions.craft(self,arg)
        elif cmd in ("buy","sell") and len(p)>1:
            count=int(p[2]) if len(p)>2 and p[2].isdigit() else 1;actions.trade(self,cmd,p[1],count)
        elif cmd=="rest":
            hours=max(1,min(int(p[1]) if len(p)>1 and p[1].isdigit() else 1,8))
            for _ in range(hours):
                if living_enemies(self.rooms[self.current_room]):print("Rest interrupted by danger.");enemy_turn(self,self.rooms[self.current_room]);break
                self.advance_time()
            else:
                self.player["health"]=min(self.player["max_health"],self.player["health"]+hours*8)
                self.player["mana"]=min(self.player["max_mana"],self.player["mana"]+hours*5);print(f"Rested {hours} hour(s).")
        elif cmd=="save":self.save()
        elif cmd=="load":self.load()
        elif cmd=="help":self.help()
        elif cmd=="quit":self.running=False
        else:print("Unknown command. Type help.")
        if self.player["health"]<=0:print("You have been defeated. Load a save or start a new journey.");self.running=False

def run():
    game=Game()
    print("\\nTHE ASHEN CROWN\\nA text RPG of old roads, lost research and a sleeping observatory.")
    print("Your journey begins in Brackenford. Type help for commands.");game.describe()
    while game.running:
        try:game.command(input("\\n> "))
        except (KeyboardInterrupt,EOFError):print("\\nGoodbye.");break
        except (ValueError,KeyError) as error:print(f"That action failed safely: {error}")