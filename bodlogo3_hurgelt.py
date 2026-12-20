class Yavgan:
    ner = "Явган"

    def une(self, km):
        return 1000 + km * 500

    def hugatsaa(self, km):
        return km * 15


class Mashin:
    ner = "Машин"

    def une(self, km):
        return 3000 + km * 300

    def hugatsaa(self, km):
        return 10 + km * 3


class Drone:
    ner = "Дрон"

    def une(self, km):
        return 5000

    def hugatsaa(self, km):
        return km * 2


def haritsuulah(hurgeltuud, km):
    print(f"{km} км хүргэлт")
    hamgiin_hyamd = min(hurgeltuud, key=lambda h: h.une(km))
    for h in hurgeltuud:
        print(f"{h.ner}: {h.une(km)}, {h.hugatsaa(km)} минут")
    print(f"Хамгийн хямд: {hamgiin_hyamd.ner}")


hurgeltuud = [Yavgan(), Mashin(), Drone()]
haritsuulah(hurgeltuud, 2)
haritsuulah(hurgeltuud, 10)
