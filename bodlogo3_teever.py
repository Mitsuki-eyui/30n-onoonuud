class Teever:
    def __init__(self, ner, hurd):
        self.ner = ner
        self._hurd = 0
        self.hurd = hurd

    @property
    def hurd(self):
        return self._hurd

    @hurd.setter
    def hurd(self, utga):
        if 0 <= utga <= 200:
            self._hurd = utga
        else:
            print(f"{self.ner}: {utga} км/ц хурд боломжгүй!")

    def medeelel(self):
        print(f"{self.ner}: {self._hurd} км/ц")


class Mashin(Teever):
    def __init__(self, ner, hurd, suudal):
        super().__init__(ner, hurd)
        self.suudal = suudal

    def medeelel(self):
        super().medeelel()
        print(f"Суудал: {self.suudal}")


class Avtobus(Mashin):
    def __init__(self, ner, hurd, suudal, chiglel):
        super().__init__(ner, hurd, suudal)
        self.chiglel = chiglel

    def medeelel(self):
        super().medeelel()
        print(f"Чиглэл: {self.chiglel}")


dugui = Teever("Дугуй", 25)
prius = Mashin("Приус", 90, 5)
avtobus = Avtobus("Автобус", 60, 40, "Сансар-Зайсан")

avtobus.hurd = 300

for t in [dugui, prius, avtobus]:
    t.medeelel()

print(isinstance(avtobus, Mashin), isinstance(prius, Avtobus))
