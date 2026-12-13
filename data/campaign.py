"""Static content for The Ashen Crown campaign."""
ITEMS = {
"rusty_sword":{"name":"Rusty sword","kind":"weapon","damage":5,"value":4,"tags":["weapon","metal"],"description":"A battered but dependable blade."},
"oak_bow":{"name":"Oak bow","kind":"weapon","damage":4,"range":4,"value":18,"tags":["weapon","wood"],"description":"A simple bow with a taut string."},
"healing_potion":{"name":"Healing potion","kind":"consumable","heal":30,"value":12,"tags":["healing","consumable"],"description":"Restores health."},
"mana_tonic":{"name":"Mana tonic","kind":"consumable","mana":20,"value":14,"tags":["consumable"],"description":"Restores mana."},
"herb":{"name":"Moon herb","kind":"material","value":3,"tags":["herb","material"],"description":"A cool, silver-veined herb."},
"iron_ore":{"name":"Iron ore","kind":"material","value":5,"tags":["ore","metal","material"],"description":"A lump of workable iron ore."},
"wood":{"name":"Hardwood","kind":"material","value":3,"tags":["wood","material"],"description":"A sturdy piece of timber."},
"wolf_pelt":{"name":"Wolf pelt","kind":"material","value":7,"tags":["pelt","material"],"description":"A thick pelt."},
"old_key":{"name":"Old key","kind":"key","value":1,"tags":["key"],"description":"A key marked with a tower sigil."},
"ancient_note":{"name":"Torn research note","kind":"lore","value":0,"tags":["lore"],"description":"A note about the sealed observatory."},
"iron_sword":{"name":"Iron sword","kind":"weapon","damage":10,"value":35,"tags":["weapon","metal"],"description":"A properly balanced iron blade."},
"sturdy_armor":{"name":"Reinforced coat","kind":"armor","defense":3,"value":30,"tags":["armor"],"description":"A leather coat reinforced with iron plates."},
"field_journal":{"name":"Field journal","kind":"journal","value":2,"tags":["journal","tool"],"description":"A physical journal for discoveries and notes."},
"crown_shard":{"name":"Crown shard","kind":"quest","value":0,"tags":["quest","magical"],"description":"A fragment humming with old magic."},
"ether_crystal":{"name":"Ether crystal","kind":"material","value":15,"tags":["crystal","material"],"description":"A crystal that holds a little magic."}}
ROOMS = {
"Village Square":{"description":"The heart of Brackenford. A fountain stands beneath an old oak.","map":["#########","#.......#","#...N...#","#.......#","#..P....#","##..D..##"],"exits":{"north":"Old Road","east":"Market","west":"Tavern","south":"Smithy"}},
"Market":{"description":"Canvas stalls crowd a narrow lane. A merchant watches the road.","map":["#########","#.......#","#..N....#","#.......#","#P......#","####D####"],"exits":{"west":"Village Square"}},
"Tavern":{"description":"Warm light spills from the Copper Kettle. Travellers trade rumours.","map":["#########","#.......#","#...N...#","#.......#","#P......#","####D####"],"exits":{"east":"Village Square"}},
"Smithy":{"description":"A small forge glows beside a cluttered workbench.","map":["#########","#.......#","#..N....#","#.......#","#P......#","####D####"],"exits":{"north":"Village Square"}},
"Old Road":{"description":"A rutted road winds north between dark pines.","map":["#########","#.......#","#..E....#","#.......#","#P......#","####D####"],"exits":{"south":"Village Square","north":"Whispering Woods"}},
"Whispering Woods":{"description":"Branches whisper overhead. The path disappears beneath moss.","map":["#########","#..E....#","#.......#","#....N..#","#P......#","####D####"],"exits":{"south":"Old Road","north":"Ruined Gate"}},
"Ruined Gate":{"description":"A broken gate marks the edge of an ancient complex.","map":["#########","#.......#","#...E...#","#.......#","#P......#","####D####"],"exits":{"south":"Whispering Woods","north":"Sunken Courtyard"}},
"Sunken Courtyard":{"description":"Rainwater fills cracked flagstones. A sealed door faces east.","map":["#########","#.......#","#..E....#","#.......#","#P......#","####D####"],"exits":{"south":"Ruined Gate","east":"Archive"}},
"Archive":{"description":"Dusty shelves surround a stone lectern and a locked coffer.","map":["#########","#.......#","#..N....#","#.......#","#P......#","####D####"],"exits":{"west":"Sunken Courtyard","north":"Observatory"}},
"Observatory":{"description":"A domed chamber opens to the night sky. The Crown shard rests on an altar.","map":["#########","#.......#","#...E...#","#.......#","#P......#","####D####"],"exits":{"south":"Archive"}}}
NPCS = {
"Mara":{"room":"Village Square","role":"elder","dialogue":"The old observatory has awakened. Find the research note in the Archive and bring me proof.","schedule":["Village Square","Tavern","Village Square","Market"]},
"Tovin":{"room":"Market","role":"merchant","dialogue":"Useful things for a dangerous road. Buy or sell with me.","schedule":["Market","Market","Tavern","Market"]},
"Bram":{"room":"Smithy","role":"smith","dialogue":"Bring ore and wood; I can turn them into something useful.","schedule":["Smithy","Smithy","Village Square","Smithy"]},
"Edda":{"room":"Tavern","role":"traveller","dialogue":"Wolves prowl the woods. The old road is no longer safe.","schedule":["Tavern","Old Road","Tavern","Tavern"]}}
ENEMIES = {
"wolf":{"name":"Forest wolf","health":22,"damage":5,"defense":0,"xp":12,"gold":3,"drops":[("wolf_pelt",1)]},
"bandit":{"name":"Road bandit","health":30,"damage":7,"defense":1,"xp":18,"gold":8,"drops":[("iron_ore",1)]},
"sentinel":{"name":"Ancient sentinel","health":48,"damage":9,"defense":2,"xp":35,"gold":15,"drops":[("ether_crystal",1)]}}
QUESTS = {
"first_steps":{"title":"A Troubled Village","giver":"Mara","description":"Investigate the Whispering Woods.","target":"wolf","required":1,"reward":{"xp":25,"gold":12,"items":["healing_potion"]}},
"lost_research":{"title":"The Lost Research","giver":"Mara","description":"Find the torn research note in the Archive and return to Mara.","target":"ancient_note","required":1,"reward":{"xp":40,"gold":20,"items":["ether_crystal"]}},
"silent_observatory":{"title":"The Silent Observatory","giver":"Mara","description":"Reach the Observatory and recover the Crown shard.","target":"crown_shard","required":1,"reward":{"xp":80,"gold":50,"items":["iron_sword"]}}}
RECIPES = {
"healing_potion":{"requires":{"herb":2},"creates":"healing_potion","count":1,"station":"any"},
"iron_sword":{"requires":{"iron_ore":3,"wood":1},"creates":"iron_sword","count":1,"station":"smithy"},
"sturdy_armor":{"requires":{"iron_ore":2,"wolf_pelt":2},"creates":"sturdy_armor","count":1,"station":"smithy"}}