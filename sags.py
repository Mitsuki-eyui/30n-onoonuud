from .baraa import Baraa


class Sags:
    def __init__(self):
        self.baraaguud = []

    def nemeh(self, baraa):
        if not isinstance(baraa, Baraa):
            raise TypeError("Зөвхөн Baraa нэмнэ")
        self.baraaguud.append(baraa)

    def __len__(self):
        return len(self.baraaguud)

    def niit(self):
        return sum(b.une for b in self.baraaguud)


def hongololt_huvi(dun):
    if dun >= 50000:
        return 15
    if dun >= 10000:
        return 5
    return 0
