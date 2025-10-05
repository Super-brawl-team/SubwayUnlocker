import json
print("Loading json files...")
INPUT_FILE = "Json/upgrades.json"
OUTPUT_FILE = "Maxed/upgrades.json"
# TODO: add the sccore multiplier thingy
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    save = json.load(f)
inner = json.loads(save["data"])
print("Json files loaded!")
if "powerupLevels" in inner:
    for key in inner["powerupLevels"]:
        inner["powerupLevels"][key] = 6
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(inner)
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(save, f, indent=2)
print("Maxed out wallet! Saved at /Maxed/upgrades.json")
