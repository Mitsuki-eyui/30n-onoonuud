class Oyutan:
    too = 0

    def __init__(self, ner, nas):
        self.ner = ner
        self.nas = nas
        Oyutan.too += 1

    @staticmethod
    def nasand_hursen(nas):
        return nas >= 18

    @classmethod
    def text_ees(cls, text):
        ner, nas = text.split(",")
        return cls(ner.strip(), int(nas.strip()))

    @classmethod
    def niit(cls):
        print(f"Нийт оюутан: {cls.too}")


o1 = Oyutan("Бат", 18)
o2 = Oyutan.text_ees("Сараа, 17")
o3 = Oyutan.text_ees("Тэмүүлэн, 19")

for o in (o1, o2, o3):
    print(o.ner, o.nas, Oyutan.nasand_hursen(o.nas))

Oyutan.niit()
