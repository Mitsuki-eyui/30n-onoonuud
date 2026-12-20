import json


class Baraa:
    def __init__(self, ner, une, too):
        self.ner = ner
        self.une = une
        self.too = too

    def __str__(self):
        return f"{self.ner}: {self.une} x {self.too}"

    def to_dict(self):
        return {"ner": self.ner, "une": self.une, "too": self.too}

    @classmethod
    def from_dict(cls, d):
        return cls(d["ner"], d["une"], d["too"])


class Aguulah:
    def __init__(self):
        self.baraaguud = []

    def nemeh(self, baraa):
        self.baraaguud.append(baraa)

    def hevleh(self):
        print(f"Агуулах: {len(self.baraaguud)} бараа")
        for b in self.baraaguud:
            print(b)

    def hadgalah(self, file):
        data = [b.to_dict() for b in self.baraaguud]
        with open(file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"{len(self.baraaguud)} бараа {file}-д хадгалагдлаа")

    @classmethod
    def achaalah(cls, file):
        aguulah = cls()
        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)
            for d in data:
                aguulah.nemeh(Baraa.from_dict(d))
        except FileNotFoundError:
            print(f"{file} олдсонгүй. Хоосон агуулах үүсгэлээ.")
        except json.JSONDecodeError:
            print(f"{file} эвдэрсэн байна. Хоосон агуулах үүсгэлээ.")
        return aguulah


a = Aguulah()
a.nemeh(Baraa("Гурил", 3500, 20))
a.nemeh(Baraa("Мах", 18000, 5))
a.nemeh(Baraa("Сонгино", 2000, 10))
a.hadgalah("aguulah.json")

a2 = Aguulah.achaalah("aguulah.json")
a2.hevleh()

a3 = Aguulah.achaalah("baihgui.json")
a3.hevleh()

with open("evderhii.json", "w", encoding="utf-8") as f:
    f.write("{ ner: Гурил")

a4 = Aguulah.achaalah("evderhii.json")
a4.hevleh()
