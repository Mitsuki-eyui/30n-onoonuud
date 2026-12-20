class Tasalbar:
    def __init__(self, kino, une=8000, too=1):
        self.kino = kino
        self.une = une
        self.too = too

    def niit(self):
        return self.une * self.too

    def hevleh(self):
        print(f"{self.kino}: {self.too} ширхэг, нийт {self.niit()}")

t1 = Tasalbar("Чингис хаан")
t2 = Tasalbar("Тэмүүжин", too=3)
t3 = Tasalbar("Хүүхэлдэйн кино", 5000, 2)

t1.hevleh()
t2.hevleh()
t3.hevleh()