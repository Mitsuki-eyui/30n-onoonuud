class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo


class Angi:
    def __init__(self, ner):
        self.ner = ner
        self.oyutnuud = []

    def nemeh(self, oyutan):
        self.oyutnuud.append(oyutan)

    def dundaj(self):
        if not self.oyutnuud:
            return 0.0
        return sum(o.onoo for o in self.oyutnuud) / len(self.oyutnuud)

    def shildeg(self):
        return max(self.oyutnuud, key=lambda o: o.onoo)

    def hevleh(self):
        print(f"{self.ner} анги, {len(self.oyutnuud)} оюутан:")
        for o in self.oyutnuud:
            print(f"{o.ner}: {o.onoo}")
        print(f"Дундаж: {self.dundaj()}")
        print(f"Шилдэг: {self.shildeg().ner}")


angi = Angi("IT 1-4")
angi.nemeh(Oyutan("Бат", 78))
angi.nemeh(Oyutan("Сараа", 92))
angi.nemeh(Oyutan("Тэмүүлэн", 85))
angi.nemeh(Oyutan("Номин", 65))
angi.hevleh()
