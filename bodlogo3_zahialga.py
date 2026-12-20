from enum import Enum


class Tolov(Enum):
    HULEEGDEJ_BUI = 1
    BELTGEJ_BUI = 2
    BELEN = 3


class Zahialga:
    dugaar_tooluur = 100

    def __init__(self, hool):
        Zahialga.dugaar_tooluur += 1
        self.dugaar = Zahialga.dugaar_tooluur
        self.hool = hool
        self._tolov = Tolov.HULEEGDEJ_BUI

    @property
    def tolov(self):
        return self._tolov

    def daraagiin_shat(self):
        if self._tolov == Tolov.BELEN:
            print(f"#{self.dugaar} аль хэдийн бэлэн болсон")
            return
        self._tolov = Tolov(self._tolov.value + 1)
        print(f"#{self.dugaar} {self.hool}: {self._tolov.name}")


z1 = Zahialga("Бууз")
z2 = Zahialga("Хуушуур")

print(z1.dugaar, z1.tolov.name)
print(z2.dugaar, z2.tolov.name)

for _ in range(3):
    z1.daraagiin_shat()

z2.daraagiin_shat()
