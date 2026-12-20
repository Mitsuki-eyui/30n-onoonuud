import json

player = {"нэр": "Бат", "түвшин": 3, "оноо": 1250}
with open("player.json", "w", encoding="utf-8") as f:
    json.dump(player, f, ensure_ascii=False, indent=2)

with open("player.json", "r", encoding="utf-8") as f:
    print(f.read().strip())
