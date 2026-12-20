class Temdeglel:
    def __init__(self, file):
        self.file = file

    def tseverleh(self):
        with open(self.file, "w", encoding="utf-8") as f:
            pass

    def nemeh(self, text):
        with open(self.file, "a", encoding="utf-8") as f:
            f.write(text + "
")

    def unshih(self):
        try:
            with open(self.file, "r", encoding="utf-8") as f:
                moruud = f.readlines()
            print(f"{self.file}: {len(moruud)} тэмдэглэл")
            for i, mor in enumerate(moruud, start=1):
                print(f"{i}. {mor.strip()}")
        except FileNotFoundError:
            print(f"{self.file}: файл олдсонгүй")


t1 = Temdeglel("temdeglel.txt")
t1.tseverleh()
t1.nemeh("Лаб 12-ыг уншсан")
t1.nemeh("JSON-ийн жишээг ажиллуулсан")
t1.nemeh("Бодлого 2-ыг маргааш хийнэ")
t1.unshih()

t2 = Temdeglel("baihgui.txt")
t2.unshih()
