class Nom:
    def __init__(self, ner, zohiogch, huudas):
        self.ner = ner
        self.zohiogch = zohiogch
        self.huudas = huudas

    def medeelel(self):
        print(self.ner)
        print(f"{self.zohiogch}, {self.huudas} хуудас")

nom1 = Nom("Говийн үлгэр", "С.Сараа", 120)
nom2 = Nom("Python эхлэл", "Б.Бат", 250)

nom1.medeelel()
nom2.medeelel()