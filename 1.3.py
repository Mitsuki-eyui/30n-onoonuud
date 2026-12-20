class Utas:
    def tsenegleh(self, huvi):
        self.tseneg = self.tseneg + huvi
        print(f"{self.ner}: {huvi}% цэнэглэлээ. Одоо {self.tseneg}%")

bat_utas = Utas()
bat_utas.ner = "Батын утас"
bat_utas.tseneg = 20

saraa_utas = Utas()
saraa_utas.ner = "Сараагийн утас"
saraa_utas.tseneg = 50

bat_utas.tsenegleh(30)
saraa_utas.tsenegleh(10)

print(bat_utas.tseneg, saraa_utas.tseneg)