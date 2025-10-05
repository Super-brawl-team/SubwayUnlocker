import json
print("Loading json files...")
INPUT_FILE = "Json/wallet.json"
OUTPUT_FILE = "Maxed/wallet.json"
BIG_VALUE = 2147483646//2   # put whatever u want ig but dont make it more then max int limit else it will turn negative/null

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    save = json.load(f)
inner = json.loads(save["data"])
print("Json files loaded!")
currencies = inner.setdefault("currencies", {})

for i in range(0, 25):
    key = str(i)
    if key not in currencies:
        # not every currecnies id are in the json file, ill just create missing ones bc why not
        currencies[key] = {
            "expirationType": 0,
            "contextType": 0,
            "contextData": {}
        }
    currencies[key]["value"] = BIG_VALUE
    currencies[key].setdefault("expirationType", 0)
    currencies[key].setdefault("contextType", 0)
    currencies[key].setdefault("contextData", {})
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(inner)
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(save, f, indent=2)
print("Maxed out wallet! Saved at /Maxed/wallet.json")
