class Oyutan:
    def __init__(self, kod, ner, onoo):
        self.kod = kod
        self.ner = ner
        self._onoo = 0
        self.onoo = onoo

    @property
    def onoo(self):
        return self._onoo

    @onoo.setter
    def onoo(self, utga):
        if 0 <= utga <= 100:
            self._onoo = utga
        else:
            print(f"{self.ner}: {utga} оноо буруу!")

    def __str__(self):
        return f"{self.kod} {self.ner}: {self._onoo}"

    def __eq__(self, busad):
        return self.kod == busad.kod

    def __lt__(self, busad):
        return self._onoo < busad._onoo


class Angi:
    def __init__(self, ner):
        self.ner = ner
        self.oyutnuud = []

    def nemeh(self, oyutan):
        if oyutan in self.oyutnuud:
            print(f"{oyutan.kod} кодтой оюутан аль хэдийн бүртгэлтэй!")
            return
        self.oyutnuud.append(oyutan)

    def jagsaalt(self):
        print(f"{self.ner}: дүнгийн жагсаалт")
        for i, o in enumerate(sorted(self.oyutnuud, reverse=True), start=1):
            print(f"{i}. {o}")


angi = Angi("IT 1-4")
angi.nemeh(Oyutan("B001", "Бат", 78))
angi.nemeh(Oyutan("B002", "Сараа", 92))
angi.nemeh(Oyutan("B003", "Тэмүүлэн", 85))
angi.nemeh(Oyutan("B002", "Сараа", 92))
angi.nemeh(Oyutan("B004", "Номин", 120))
angi.jagsaalt()
