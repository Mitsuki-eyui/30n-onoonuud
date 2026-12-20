class Hadgalamj:
    def __init__(self, ezen, uldegdel=0):
        self.ezen = ezen
        self.uldegdel = uldegdel

    def medeelel(self):
        print(f"{self.ezen}: үлдэгдэл {self.uldegdel}")

    def hiih(self, dun):
        self.uldegdel += dun
        self.medeelel()

    def avah(self, dun):
        if dun > self.uldegdel:
            print("Үлдэгдэл хүрэлцэхгүй байна!")
        else:
            self.uldegdel -= dun
        self.medeelel()

dans = Hadgalamj("Бат")
dans.medeelel()
dans.hiih(10000)
dans.avah(3000)
dans.avah(20000)