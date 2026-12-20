class ZahialgaAldaa(Exception):
    pass


class HoolDuussan(ZahialgaAldaa):
    pass


class BuruuToo(ZahialgaAldaa):
    pass


class GalTogoo:
    def __init__(self):
        self.uldegdel = {"Бууз": 10, "Хуушуур": 3}

    def zahialah(self, hool, too):
        if too <= 0:
            raise BuruuToo(f"{hool}: {too} гэсэн тоо буруу")
        if hool not in self.uldegdel:
            raise ZahialgaAldaa(f"{hool} манай цэсэнд байхгүй")
        if too > self.uldegdel[hool]:
            raise HoolDuussan(f"{hool}: {too} хүссэн, {self.uldegdel[hool]} үлдсэн")
        self.uldegdel[hool] -= too
        return f"{hool} x {too} бэлэн"


togoo = GalTogoo()
zahialguud = [("Бууз", 4), ("Хуушуур", 5), ("Бууз", 0), ("Пицца", 1), ("Хуушуур", 3)]
amjilttai = 0

for hool, too in zahialguud:
    try:
        hariu = togoo.zahialah(hool, too)
    except HoolDuussan as e:
        print(f"Дууссан: {e}")
    except BuruuToo as e:
        print(f"Буруу тоо: {e}")
    except ZahialgaAldaa as e:
        print(f"Бусад алдаа: {e}")
    else:
        print(f"ОК: {hariu}")
        amjilttai += 1

print(f"Амжилттай: {amjilttai}, Үлдэгдэл: {togoo.uldegdel}")
