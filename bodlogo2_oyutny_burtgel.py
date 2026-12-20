class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo

    @property
    def onoo(self):
        return self._onoo

    @onoo.setter
    def onoo(self, shine):
        if not isinstance(shine, int):
            raise TypeError(f"Оноо бүхэл тоо байх ёстой: {shine}")
        if not (0 <= shine <= 100):
            raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {shine}")
        self._onoo = shine


ogogdol = [("Бат", 78), ("Сараа", 120), ("Тэмүүлэн", "наян"), ("Номин", 95)]
burtgegdsen = []

for ner, onoo in ogogdol:
    try:
        o = Oyutan(ner, onoo)
        burtgegdsen.append(o)
    except (TypeError, ValueError) as e:
        print(f"{ner}: {type(e).__name__} - {e}")

print("Бүртгэгдсэн:")
for o in burtgegdsen:
    print(f"{o.ner}: {o.onoo}")
