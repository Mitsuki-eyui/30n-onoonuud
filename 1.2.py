class Nohoi:
    def medeelel(self):
        print(f"Нэр: {self.ner}, Нас: {self.nas}")

    def hutsah(self):
        print(f"{self.ner}: Ваф ваф!")

n = Nohoi()
n.ner = "Хэсэг"
n.nas = 3

n.medeelel()
n.hutsah()