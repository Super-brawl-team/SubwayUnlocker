import json
print("Loading json files...")
with open("Json/characters_inventory.json", "r", encoding="utf-8") as f:
    save = json.load(f)
data = json.loads(save["data"])
with open("Json/characters.json", "r", encoding="utf-8") as f:
    characters_schema = json.load(f)
all_characters = characters_schema["characters"]
print("Json files loaded!")
for char_id, char_info in all_characters.items():
    outfits = [o["id"] for o in char_info["outfits"]]
    data["owned"][char_id] = {
        "id": char_id,
        "ownedOutfits": outfits,
        "lastOutfit": outfits[-1]
    }
data["selected"]["character"] = list(all_characters.keys())[0]
data["selected"]["outfit"] = all_characters[list(all_characters.keys())[0]]["outfits"][0]["id"]
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(data)
with open("Maxed/characters_inventory.json", "w", encoding="utf-8") as f:
    json.dump(save, f, indent=2)
print("Maxed out characters and outfits! Saved at /Maxed/characters_inventory.json")
