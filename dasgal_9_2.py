import json

class BuuzShop:
    def __init__(self, orders=None):
        self.orders = orders if orders is not None else []

    def add(self, name, qty):
        self.orders.append({"name": name, "qty": qty})

    def total(self):
        return sum(o["qty"] * 1500 for o in self.orders)

    def save(self, filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.orders, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, filename):
        with open(filename, "r", encoding="utf-8") as f:
            orders = json.load(f)
        return cls(orders)

shop = BuuzShop()
shop.add("Бат", 10)
shop.add("Сараа", 5)
shop.save("shop.json")

loaded_shop = BuuzShop.load("shop.json")
for o in loaded_shop.orders:
    print(f"{o['name']} {o['qty']} бууз")
print(f"Нийт: {loaded_shop.total()}₮")
