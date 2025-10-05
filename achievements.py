import json
print("Loading json file...")
with open("Json/achievements.json", "r", encoding="utf-8") as f:
    save = json.load(f)
inner = json.loads(save["data"])
print("Json file loaded!")
for ach_id, ach in inner["achievementEntries"].items():
    goals = ach["goals"]
    max_goal = goals[-1]
    ach["progress"] = max_goal
    ach["highestProgress"] = max_goal
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(inner)
with open("Maxed/achievements.json", "w", encoding="utf-8") as f:
    json.dump(save, f, indent=2)
print(f"Maxed out achievements! Saved at /Maxed/achievements.json")