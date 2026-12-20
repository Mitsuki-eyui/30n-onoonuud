class Amitan:
    def __init__(self, ner, nas):
        self.ner = ner
        self.nas = nas

    def medeelel(self):
        print(f"{self.ner}, {self.nas} настай")

    def idah(self):
        print(f"{self.ner} идэж байна")


class Nohoi(Amitan):
    def hutsah(self):
        print(f"{self.ner}: Ваф ваф!")


class Muur(Amitan):
    def miyaaglah(self):
        print(f"{self.ner}: Мяу!")


nohoi = Nohoi("Хэсэг", 3)
nohoi.medeelel()
nohoi.idah()
nohoi.hutsah()

muur = Muur("Цагаахан", 2)
muur.medeelel()
muur.idah()
muur.miyaaglah()
