import json
print("Loading json files...")
with open("Json/profile_frame.json", "r", encoding="utf-8") as f:
    save = json.load(f)
data = json.loads(save["data"])
with open("Json/playerprofile.json", "r", encoding="utf-8") as f:
    frames_schema = json.load(f)
all_frames = frames_schema["profileFrames"]
print("Json files loaded!")
new_owned = { pid: {"id": pid, "isSeen": True} for pid in all_frames }
data["owned"] = new_owned
print("Changes got succesfully made, applying now")
save["data"] = json.dumps(data, separators=(',', ':'))
final_json = json.dumps(save, indent=2)
with open("Maxed/profile_frame.json", "w", encoding="utf-8") as f:
    f.write(final_json)

print("Maxed out player frames! Saved at /Maxed/profile_frame.json")
