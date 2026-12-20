class Nom:
    def __init__(self, ner, zohiogch):
        self.ner = ner
        self.zohiogch = zohiogch

    def medeelel(self):
        return f"{self.ner} ({self.zohiogch})"


class ElektronNom(Nom):
    def __init__(self, ner, zohiogch, hemjee):
        super().__init__(ner, zohiogch)
        self.hemjee = hemjee

    def medeelel(self):
        return f"{super().medeelel()} - {self.hemjee} MB"


class NomiinSan:
    def __init__(self, ner):
        self.ner = ner
        self.nomuud = []

    def nemeh(self, nom):
        self.nomuud.append(nom)

    def hevleh(self):
        print(f"{self.ner}: {len(self.nomuud)} ном")
        for i, nom in enumerate(self.nomuud, start=1):
            print(f"{i}. {nom.medeelel()}")

    def haih(self, ner):
        for nom in self.nomuud:
            if nom.ner == ner:
                print(f"Олдлоо: {nom.medeelel()}")
                return nom
        print(f"'{ner}' ном олдсонгүй")
        return None


san = NomiinSan("Коллежийн номын сан")
san.nemeh(Nom("Говийн үлгэр", "С.Сараа"))
san.nemeh(ElektronNom("Python эхлэл", "Б.Бат", 12))
san.nemeh(Nom("Математик", "Д.Дорж"))
san.hevleh()

san.haih("Python эхлэл")
san.haih("Физик")
print(ElektronNom.__mro__)
