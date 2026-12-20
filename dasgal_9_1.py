import json

class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def to_dict(self):
        return {"name": self.name, "price": self.price}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["price"])

menu = [Food("Бууз", 1500), Food("Хуушуур", 2000)]
with open("menu.json", "w", encoding="utf-8") as f:
    json.dump([item.to_dict() for item in menu], f, ensure_ascii=False, indent=2)

with open("menu.json", "r", encoding="utf-8") as f:
    loaded_menu = [Food.from_dict(d) for d in json.load(f)]

for item in loaded_menu:
    print(item.name, item.price)
