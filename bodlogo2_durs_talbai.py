from abc import ABC, abstractmethod


class Durs(ABC):
    def __init__(self, ner):
        self.ner = ner

    @abstractmethod
    def talbai(self):
        pass


class TegshUntsugt(Durs):
    def __init__(self, urt, urgun):
        super().__init__("Тэгш өнцөгт")
        self.urt = urt
        self.urgun = urgun

    def talbai(self):
        return self.urt * self.urgun


class Kvadrat(Durs):
    def __init__(self, tal):
        super().__init__("Квадрат")
        self.tal = tal

    def talbai(self):
        return self.tal * self.tal


class Gurvaljin(Durs):
    def __init__(self, suuri, undur):
        super().__init__("Гурвалжин")
        self.suuri = suuri
        self.undur = undur

    def talbai(self):
        return self.suuri * self.undur / 2


def niit_talbai(dursuud):
    niit = 0
    for d in dursuud:
        t = d.talbai()
        print(f"{d.ner}: {t}")
        niit += t
    return niit


def hamgiin_tom(dursuud):
    return max(dursuud, key=lambda d: d.talbai())


dursuud = [TegshUntsugt(5, 3), Kvadrat(4), Gurvaljin(6, 7)]
niit = niit_talbai(dursuud)
tom = hamgiin_tom(dursuud)

print(f"Нийт талбай: {niit}")
print(f"Хамгийн том: {tom.ner}")
