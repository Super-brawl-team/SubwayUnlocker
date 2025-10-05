import json
print("Loading json files...")
with open("Json/boards_inventory.json", "r", encoding="utf-8") as f:
    save = json.load(f)
data = json.loads(save["data"])
with open("Json/boards.json", "r", encoding="utf-8") as f:
    boards_schema = json.load(f)
all_boards = boards_schema["boards"]
print("Json files loaded!")
for board_id, board_info in all_boards.items():
    upgrades = [u["id"] for u in board_info.get("upgrades", [])]
    data["owned"][board_id] = {
        "id": board_id,
        "ownedUpgrades": {u: True for u in upgrades}
    }
if isinstance(data["selected"], str): # for some reason it was str instead of json bruv
    data["selected"] = {"board": data["selected"]}
data["selected"]["board"] = list(all_boards.keys())[0]
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(data)
with open("Maxed/boards_inventory.json", "w", encoding="utf-8") as f:
    json.dump(save, f, indent=2)
print("Maxed out boards! Saved at /Maxed/boards_inventory.json")