import json

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def save(self):
        with open(f"{self.owner}.json", "w", encoding="utf-8") as f:
            json.dump({"owner": self.owner, "balance": self.balance}, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, owner):
        try:
            with open(f"{owner}.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                return cls(data["owner"], data["balance"])
        except FileNotFoundError:
            return cls(owner, 0)

acc1 = Account("Бат", 50000)
acc1.save()

bat = Account.load("Бат")
saraa = Account.load("Сараа")

print(f"{bat.owner} {bat.balance}₮")
print(f"{saraa.owner} {saraa.balance}₮")
