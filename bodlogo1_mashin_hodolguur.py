class Hodolguur:
    def __init__(self, huch):
        self.huch = huch

    def asaah(self):
        print(f"{self.huch} морины хүчтэй хөдөлгүүр асав. Тр-р-р!")


class Mashin:
    def __init__(self, ner, hodolguur):
        self.ner = ner
        self.hodolguur = hodolguur

    def yavah(self):
        print(f"{self.ner} хөдлөхөд бэлэн боллоо")
        self.hodolguur.asaah()
        print(f"{self.ner} явлаа!")


hodolguur = Hodolguur(150)
mashin = Mashin("Приус", hodolguur)
mashin.yavah()
print(f"Хөдөлгүүрийн хүч: {mashin.hodolguur.huch}")
