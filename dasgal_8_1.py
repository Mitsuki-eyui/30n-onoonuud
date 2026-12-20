import json

with open("player.json", "w", encoding="utf-8") as f:
    json.dump({"нэр": "Бат", "түвшин": 3, "оноо": 1250}, f, ensure_ascii=False)

with open("player.json", "r", encoding="utf-8") as f:
    p = json.load(f)
    print(f"{p['нэр']} {p['түвшин']}-р түвшинд {p['оноо']} оноотой")
