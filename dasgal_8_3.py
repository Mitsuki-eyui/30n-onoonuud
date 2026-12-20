import json

def load_settings(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"дуу": True, "хэл": "mn"}

with open("ok.json", "w", encoding="utf-8") as f:
    json.dump({"дуу": False, "хэл": "en"}, f, ensure_ascii=False)

with open("bad.json", "w", encoding="utf-8") as f:
    f.write('{"дуу": False,')

print(load_settings("ok.json"))
print(load_settings("bad.json"))
print(load_settings("none.json"))
