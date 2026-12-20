class Sags:
    def __init__(self, ezen):
        self.ezen = ezen
        self.baraa = []

    def nemeh(self, ner, une):
        self.baraa.append((ner, une))

    def niit(self):
        return sum(une for _, une in self.baraa)

    def __len__(self):
        return len(self.baraa)

    def __getitem__(self, index):
        return self.baraa[index]

    def __contains__(self, ner):
        return any(n == ner for n, _ in self.baraa)

    def __add__(self, busad):
        shine = Sags(f"{self.ezen} ба {busad.ezen}")
        shine.baraa = self.baraa + busad.baraa
        return shine

    def __str__(self):
        return f"{self.ezen}: {len(self)} бараа, {self.niit()}"


bat = Sags("Бат")
bat.nemeh("Талх", 2500)
bat.nemeh("Сүү", 3000)

saraa = Sags("Сараа")
saraa.nemeh("Алим", 4000)

print(bat)
print(saraa)
print(bat[0])
print("Сүү" in bat, "Алим" in bat)

niilsen = bat + saraa
print(niilsen)
for ner, une in niilsen:
    print(f"{ner}: {une}")
