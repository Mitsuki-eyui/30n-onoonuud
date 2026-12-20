class Ajiltan:
    def __init__(self, ner, tsalin):
        self.ner = ner
        self.tsalin = tsalin

    def orlogo(self):
        return self.tsalin

    def medeelel(self):
        print(f"{self.ner}: орлого {self.orlogo()}")


class Menejer(Ajiltan):
    def __init__(self, ner, tsalin, bagiin_too):
        super().__init__(ner, tsalin)
        self.bagiin_too = bagiin_too

    def orlogo(self):
        return super().orlogo() + self.bagiin_too * 50000

    def medeelel(self):
        super().medeelel()
        print(f"Багийн гишүүд: {self.bagiin_too}")


bat = Ajiltan("Бат", 1500000)
saraa = Menejer("Сараа", 2000000, 4)

bat.medeelel()
saraa.medeelel()
